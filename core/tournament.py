"""
囚徒困境锦标赛引擎模块

该模块实现了囚徒困境的策略锦标赛，包括：
- 循环锦标赛（所有策略两两对阵）
- 噪声机制（以概率翻转行为）
- 多次锦标赛统计
"""

import random
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Type
import numpy as np
from core.payoff import PayoffMatrix, COOPERATE, DEFECT
from core.strategy import Strategy
from core.game import RepeatedGame, ProbabilisticGame


@dataclass
class MatchResult:
    """单场对战结果"""
    strategy1_name: str
    strategy2_name: str
    score1: float
    score2: float
    
    def to_dict(self) -> Dict:
        return {
            'strategy1': self.strategy1_name,
            'strategy2': self.strategy2_name,
            'score1': self.score1,
            'score2': self.score2
        }


@dataclass
class TournamentResult:
    """锦标赛结果"""
    rankings: List[Dict]
    match_matrix: np.ndarray
    strategy_names: List[str]
    total_matches: int
    
    def to_dict(self) -> Dict:
        return {
            'rankings': self.rankings,
            'match_matrix': self.match_matrix.tolist(),
            'strategy_names': self.strategy_names,
            'total_matches': self.total_matches
        }


class Tournament:
    """循环锦标赛引擎
    
    实现所有策略两两对阵的循环锦标赛，统计总分排名。
    
    Attributes:
        rounds (int): 每场对战的轮次
        payoff_matrix (PayoffMatrix): 收益矩阵
        noise (float): 噪声概率，行为被翻转的概率
        continuation_prob (float): 继续概率（用于概率终止博弈）
        discount_factor (float): 折扣因子
    
    Example:
        >>> from strategies.basic import AlwaysCooperate, AlwaysDefect
        >>> from strategies.reciprocal import TitForTat
        >>> tournament = Tournament(rounds=100)
        >>> strategies = [AlwaysCooperate(), AlwaysDefect(), TitForTat()]
        >>> result = tournament.run(strategies)
        >>> print(result.rankings)
    """
    
    def __init__(
        self,
        rounds: int = 100,
        payoff_matrix: Optional[PayoffMatrix] = None,
        noise: float = 0.0,
        continuation_prob: Optional[float] = None,
        discount_factor: float = 1.0
    ):
        """
        初始化锦标赛引擎
        
        Args:
            rounds (int): 每场对战的轮次，默认100
            payoff_matrix (PayoffMatrix, optional): 收益矩阵
            noise (float): 噪声概率，范围 [0, 1)，默认0
            continuation_prob (float, optional): 继续概率，如果设置则使用概率终止博弈
            discount_factor (float): 折扣因子，默认1.0
        """
        self.rounds = rounds
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
        self.noise = noise
        self.continuation_prob = continuation_prob
        self.discount_factor = discount_factor
    
    def _play_with_noise(self, strategy1: Strategy, strategy2: Strategy) -> tuple:
        """执行带噪声的多轮博弈"""
        strategy1.reset()
        strategy2.reset()
        
        total_payoff1 = 0.0
        total_payoff2 = 0.0
        
        for _ in range(self.rounds):
            action1 = strategy1.choose()
            action2 = strategy2.choose()
            
            if self.noise > 0:
                if random.random() < self.noise:
                    action1 = DEFECT if action1 == COOPERATE else COOPERATE
                if random.random() < self.noise:
                    action2 = DEFECT if action2 == COOPERATE else COOPERATE
            
            payoff1, payoff2 = self.payoff_matrix.get_payoff(action1, action2)
            
            strategy1.update(action1, action2)
            strategy2.update(action2, action1)
            
            total_payoff1 += payoff1
            total_payoff2 += payoff2
        
        return total_payoff1, total_payoff2
    
    def run(
        self, 
        strategies: List[Strategy],
        repetitions: int = 1
    ) -> TournamentResult:
        """
        运行循环锦标赛
        
        Args:
            strategies (List[Strategy]): 参赛策略列表
            repetitions (int): 重复次数，取平均分
        
        Returns:
            TournamentResult: 锦标赛结果
        """
        n = len(strategies)
        strategy_names = [s.name for s in strategies]
        
        match_matrix = np.zeros((n, n))
        total_scores = {name: 0.0 for name in strategy_names}
        match_count = 0
        
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                
                s1 = strategies[i]
                s2 = strategies[j]
                
                avg_score1 = 0.0
                avg_score2 = 0.0
                
                for _ in range(repetitions):
                    if self.continuation_prob is not None:
                        game = ProbabilisticGame(
                            continuation_prob=self.continuation_prob,
                            discount_factor=self.discount_factor,
                            payoff_matrix=self.payoff_matrix
                        )
                        result = game.play(s1, s2)
                        score1, score2 = result.total_payoff1, result.total_payoff2
                    elif self.noise > 0:
                        score1, score2 = self._play_with_noise(s1, s2)
                    else:
                        game = RepeatedGame(rounds=self.rounds, payoff_matrix=self.payoff_matrix)
                        result = game.play(s1, s2)
                        score1, score2 = result.total_payoff1, result.total_payoff2
                    
                    avg_score1 += score1
                    avg_score2 += score2
                
                avg_score1 /= repetitions
                avg_score2 /= repetitions
                
                match_matrix[i, j] = avg_score1
                total_scores[strategy_names[i]] += avg_score1
                match_count += 1
        
        sorted_scores = sorted(total_scores.items(), key=lambda x: x[1], reverse=True)
        rankings = [
            {'rank': i + 1, 'strategy': name, 'score': score}
            for i, (name, score) in enumerate(sorted_scores)
        ]
        
        return TournamentResult(
            rankings=rankings,
            match_matrix=match_matrix,
            strategy_names=strategy_names,
            total_matches=match_count
        )


class StrategyRegistry:
    """策略注册器
    
    用于管理和注册自定义策略。
    
    Example:
        >>> registry = StrategyRegistry()
        >>> registry.register(MyCustomStrategy)
        >>> strategies = registry.get_all_strategies()
    """
    
    _strategies: Dict[str, Type[Strategy]] = {}
    
    @classmethod
    def register(cls, strategy_class: Type[Strategy]) -> None:
        """
        注册策略类
        
        Args:
            strategy_class (Type[Strategy]): 策略类
        """
        instance = strategy_class()
        cls._strategies[instance.name] = strategy_class
    
    @classmethod
    def get(cls, name: str) -> Optional[Type[Strategy]]:
        """
        获取策略类
        
        Args:
            name (str): 策略名称
        
        Returns:
            Type[Strategy]: 策略类，如果不存在返回None
        """
        return cls._strategies.get(name)
    
    @classmethod
    def get_all(cls) -> Dict[str, Type[Strategy]]:
        """
        获取所有注册的策略
        
        Returns:
            Dict[str, Type[Strategy]]: 策略名称到策略类的映射
        """
        return cls._strategies.copy()
    
    @classmethod
    def list_names(cls) -> List[str]:
        """
        列出所有策略名称
        
        Returns:
            List[str]: 策略名称列表
        """
        return list(cls._strategies.keys())
    
    @classmethod
    def clear(cls) -> None:
        """清空注册表"""
        cls._strategies.clear()
