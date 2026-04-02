"""
囚徒困境博弈引擎模块

该模块实现了囚徒困境的各种博弈模式，包括：
- 单轮博弈
- 有限次重复博弈
- 概率终止博弈（无限次博弈的模拟）
"""

import random
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple
from core.payoff import PayoffMatrix, COOPERATE, DEFECT
from core.strategy import Strategy


@dataclass
class GameResult:
    """单轮博弈结果"""
    action1: str
    action2: str
    payoff1: float
    payoff2: float
    
    def to_dict(self) -> Dict:
        return {
            'action1': self.action1,
            'action2': self.action2,
            'payoff1': self.payoff1,
            'payoff2': self.payoff2
        }


@dataclass
class RepeatedGameResult:
    """多轮博弈结果"""
    rounds: int
    history: List[Dict]
    total_payoff1: float
    total_payoff2: float
    cooperation_rate1: float
    cooperation_rate2: float
    
    def to_dict(self) -> Dict:
        return {
            'rounds': self.rounds,
            'history': self.history,
            'total_payoff1': self.total_payoff1,
            'total_payoff2': self.total_payoff2,
            'cooperation_rate1': self.cooperation_rate1,
            'cooperation_rate2': self.cooperation_rate2
        }


class Game:
    """单轮博弈引擎
    
    实现最基础的囚徒困境博弈，两个策略各选一次行为，返回各自收益。
    
    Attributes:
        payoff_matrix (PayoffMatrix): 收益矩阵
    
    Example:
        >>> from strategies.basic import AlwaysCooperate, AlwaysDefect
        >>> game = Game()
        >>> result = game.play(AlwaysCooperate(), AlwaysDefect())
        >>> print(result)
        GameResult(action1='C', action2='D', payoff1=0, payoff2=5)
    """
    
    def __init__(self, payoff_matrix: Optional[PayoffMatrix] = None):
        """
        初始化博弈引擎
        
        Args:
            payoff_matrix (PayoffMatrix, optional): 收益矩阵，默认使用经典矩阵
        """
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
    
    def play(self, strategy1: Strategy, strategy2: Strategy) -> GameResult:
        """
        执行单轮博弈
        
        Args:
            strategy1 (Strategy): 玩家1的策略
            strategy2 (Strategy): 玩家2的策略
        
        Returns:
            GameResult: 博弈结果，包含双方行为和收益
        
        Note:
            博弈后，双方策略的历史记录会被更新
        """
        action1 = strategy1.choose()
        action2 = strategy2.choose()
        
        payoff1, payoff2 = self.payoff_matrix.get_payoff(action1, action2)
        
        strategy1.update(action1, action2)
        strategy2.update(action2, action1)
        
        return GameResult(
            action1=action1,
            action2=action2,
            payoff1=payoff1,
            payoff2=payoff2
        )


class RepeatedGame:
    """有限次重复博弈引擎
    
    实现固定轮次的重复博弈，记录每轮历史并提供统计分析。
    
    Attributes:
        rounds (int): 博弈轮次
        payoff_matrix (PayoffMatrix): 收益矩阵
    
    Example:
        >>> from strategies.basic import AlwaysCooperate, AlwaysDefect
        >>> game = RepeatedGame(rounds=10)
        >>> result = game.play(AlwaysCooperate(), AlwaysDefect())
        >>> print(f"总收益: {result.total_payoff1} vs {result.total_payoff2}")
    """
    
    def __init__(self, rounds: int, payoff_matrix: Optional[PayoffMatrix] = None):
        """
        初始化重复博弈引擎
        
        Args:
            rounds (int): 博弈轮次
            payoff_matrix (PayoffMatrix, optional): 收益矩阵
        """
        self.rounds = rounds
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
    
    def play(self, strategy1: Strategy, strategy2: Strategy) -> RepeatedGameResult:
        """
        执行多轮博弈
        
        Args:
            strategy1 (Strategy): 玩家1的策略
            strategy2 (Strategy): 玩家2的策略
        
        Returns:
            RepeatedGameResult: 博弈结果，包含历史记录和统计信息
        """
        strategy1.reset()
        strategy2.reset()
        
        history = []
        total_payoff1 = 0.0
        total_payoff2 = 0.0
        cooperate_count1 = 0
        cooperate_count2 = 0
        
        for round_num in range(self.rounds):
            action1 = strategy1.choose()
            action2 = strategy2.choose()
            
            payoff1, payoff2 = self.payoff_matrix.get_payoff(action1, action2)
            
            strategy1.update(action1, action2)
            strategy2.update(action2, action1)
            
            total_payoff1 += payoff1
            total_payoff2 += payoff2
            
            if action1 == COOPERATE:
                cooperate_count1 += 1
            if action2 == COOPERATE:
                cooperate_count2 += 1
            
            history.append({
                'round': round_num + 1,
                'action1': action1,
                'action2': action2,
                'payoff1': payoff1,
                'payoff2': payoff2,
                'cumulative_payoff1': total_payoff1,
                'cumulative_payoff2': total_payoff2
            })
        
        cooperation_rate1 = cooperate_count1 / self.rounds
        cooperation_rate2 = cooperate_count2 / self.rounds
        
        return RepeatedGameResult(
            rounds=self.rounds,
            history=history,
            total_payoff1=total_payoff1,
            total_payoff2=total_payoff2,
            cooperation_rate1=cooperation_rate1,
            cooperation_rate2=cooperation_rate2
        )


class ProbabilisticGame:
    """概率终止博弈引擎
    
    模拟无限次重复博弈：每轮以概率 w 继续，以概率 1-w 终止。
    支持折扣因子，未来收益按 δ^t 折算。
    
    Attributes:
        continuation_prob (float): 继续概率 w
        discount_factor (float): 折扣因子 δ
        payoff_matrix (PayoffMatrix): 收益矩阵
    
    Example:
        >>> from strategies.reciprocal import TitForTat
        >>> game = ProbabilisticGame(continuation_prob=0.9, discount_factor=0.9)
        >>> result = game.play(TitForTat(), TitForTat())
    """
    
    def __init__(
        self, 
        continuation_prob: float = 0.9,
        discount_factor: float = 1.0,
        payoff_matrix: Optional[PayoffMatrix] = None
    ):
        """
        初始化概率终止博弈引擎
        
        Args:
            continuation_prob (float): 每轮继续的概率，范围 (0, 1)
            discount_factor (float): 折扣因子，范围 (0, 1]
            payoff_matrix (PayoffMatrix, optional): 收益矩阵
        """
        if not 0 < continuation_prob < 1:
            raise ValueError("continuation_prob 必须在 (0, 1) 范围内")
        if not 0 < discount_factor <= 1:
            raise ValueError("discount_factor 必须在 (0, 1] 范围内")
        
        self.continuation_prob = continuation_prob
        self.discount_factor = discount_factor
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
    
    def play(self, strategy1: Strategy, strategy2: Strategy) -> RepeatedGameResult:
        """
        执行概率终止博弈
        
        Args:
            strategy1 (Strategy): 玩家1的策略
            strategy2 (Strategy): 玩家2的策略
        
        Returns:
            RepeatedGameResult: 博弈结果
        """
        strategy1.reset()
        strategy2.reset()
        
        history = []
        total_payoff1 = 0.0
        total_payoff2 = 0.0
        cooperate_count1 = 0
        cooperate_count2 = 0
        round_num = 0
        
        while True:
            if round_num > 0 and random.random() > self.continuation_prob:
                break
            
            round_num += 1
            action1 = strategy1.choose()
            action2 = strategy2.choose()
            
            payoff1, payoff2 = self.payoff_matrix.get_payoff(action1, action2)
            
            discounted_payoff1 = payoff1 * (self.discount_factor ** (round_num - 1))
            discounted_payoff2 = payoff2 * (self.discount_factor ** (round_num - 1))
            
            strategy1.update(action1, action2)
            strategy2.update(action2, action1)
            
            total_payoff1 += discounted_payoff1
            total_payoff2 += discounted_payoff2
            
            if action1 == COOPERATE:
                cooperate_count1 += 1
            if action2 == COOPERATE:
                cooperate_count2 += 1
            
            history.append({
                'round': round_num,
                'action1': action1,
                'action2': action2,
                'payoff1': payoff1,
                'payoff2': payoff2,
                'discounted_payoff1': discounted_payoff1,
                'discounted_payoff2': discounted_payoff2,
                'cumulative_payoff1': total_payoff1,
                'cumulative_payoff2': total_payoff2
            })
        
        cooperation_rate1 = cooperate_count1 / round_num if round_num > 0 else 0
        cooperation_rate2 = cooperate_count2 / round_num if round_num > 0 else 0
        
        return RepeatedGameResult(
            rounds=round_num,
            history=history,
            total_payoff1=total_payoff1,
            total_payoff2=total_payoff2,
            cooperation_rate1=cooperation_rate1,
            cooperation_rate2=cooperation_rate2
        )
