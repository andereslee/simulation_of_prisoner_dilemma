"""
囚徒困境演化博弈引擎模块

该模块实现了种群层面的演化动态，包括：
- 复制动态（Replicator Dynamics）
- 突变机制
- 入侵分析
- Moran过程
"""

import random
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple
import numpy as np
from core.payoff import PayoffMatrix
from core.strategy import Strategy
from core.game import RepeatedGame


@dataclass
class Individual:
    """种群中的个体"""
    strategy: Strategy
    fitness: float = 0.0
    
    def __post_init__(self):
        self.strategy_class = type(self.strategy)


@dataclass
class EvolutionResult:
    """演化模拟结果"""
    generations: int
    history: List[Dict]
    final_distribution: Dict[str, float]
    cooperation_rate_over_time: List[float]
    
    def to_dict(self) -> Dict:
        return {
            'generations': self.generations,
            'history': self.history,
            'final_distribution': self.final_distribution,
            'cooperation_rate_over_time': self.cooperation_rate_over_time
        }


class Evolution:
    """演化博弈引擎
    
    实现种群层面的演化动态模拟。
    
    Attributes:
        population_size (int): 种群大小
        rounds_per_generation (int): 每世代对弈轮次
        generations (int): 总世代数
        mutation_rate (float): 突变率
        payoff_matrix (PayoffMatrix): 收益矩阵
    
    Example:
        >>> from strategies.basic import AlwaysCooperate, AlwaysDefect
        >>> from strategies.reciprocal import TitForTat
        >>> evo = Evolution(population_size=100, generations=500)
        >>> strategies = [AlwaysCooperate(), AlwaysDefect(), TitForTat()]
        >>> result = evo.run(strategies, initial_distribution=[0.33, 0.33, 0.34])
    """
    
    def __init__(
        self,
        population_size: int = 100,
        rounds_per_generation: int = 50,
        generations: int = 500,
        mutation_rate: float = 0.01,
        payoff_matrix: Optional[PayoffMatrix] = None
    ):
        """
        初始化演化引擎
        
        Args:
            population_size (int): 种群大小，默认100
            rounds_per_generation (int): 每世代对弈轮次，默认50
            generations (int): 总世代数，默认500
            mutation_rate (float): 突变率，默认0.01
            payoff_matrix (PayoffMatrix, optional): 收益矩阵
        """
        self.population_size = population_size
        self.rounds_per_generation = rounds_per_generation
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
    
    def _initialize_population(
        self,
        strategy_classes: List[type],
        initial_distribution: Optional[List[float]] = None
    ) -> List[Individual]:
        """初始化种群"""
        population = []
        
        if initial_distribution is None:
            equal_prob = 1.0 / len(strategy_classes)
            initial_distribution = [equal_prob] * len(strategy_classes)
        
        for _ in range(self.population_size):
            r = random.random()
            cumulative = 0.0
            for i, prob in enumerate(initial_distribution):
                cumulative += prob
                if r <= cumulative:
                    population.append(Individual(strategy=strategy_classes[i]()))
                    break
        
        return population
    
    def _calculate_fitness(self, population: List[Individual]) -> None:
        """计算适应度"""
        game = RepeatedGame(rounds=self.rounds_per_generation, payoff_matrix=self.payoff_matrix)
        
        for individual in population:
            individual.fitness = 0.0
            individual.strategy.reset()
        
        for i, ind1 in enumerate(population):
            for j, ind2 in enumerate(population):
                if i >= j:
                    continue
                
                result = game.play(ind1.strategy, ind2.strategy)
                
                ind1.fitness += result.total_payoff1
                ind2.fitness += result.total_payoff2
    
    def _replicate(self, population: List[Individual], strategy_classes: List[type]) -> List[Individual]:
        """复制动态"""
        total_fitness = sum(ind.fitness for ind in population)
        
        if total_fitness == 0:
            return self._initialize_population(strategy_classes)
        
        new_population = []
        
        for _ in range(self.population_size):
            if random.random() < self.mutation_rate:
                new_strategy = random.choice(strategy_classes)()
                new_population.append(Individual(strategy=new_strategy))
            else:
                r = random.random() * total_fitness
                cumulative = 0.0
                for ind in population:
                    cumulative += ind.fitness
                    if r <= cumulative:
                        new_population.append(Individual(strategy=type(ind.strategy)()))
                        break
        
        return new_population
    
    def _get_distribution(self, population: List[Individual]) -> Dict[str, float]:
        """获取策略分布"""
        counts = {}
        for ind in population:
            name = ind.strategy.name
            counts[name] = counts.get(name, 0) + 1
        
        return {name: count / self.population_size for name, count in counts.items()}
    
    def _get_cooperation_rate(self, population: List[Individual]) -> float:
        """获取合作率"""
        cooperate_count = 0
        total = 0
        
        for ind in population:
            if hasattr(ind.strategy, 'history_self'):
                cooperate_count += sum(1 for a in ind.strategy.history_self if a == 'C')
                total += len(ind.strategy.history_self)
        
        return cooperate_count / total if total > 0 else 0.0
    
    def run(
        self,
        strategy_classes: List[type],
        initial_distribution: Optional[List[float]] = None
    ) -> EvolutionResult:
        """
        运行演化模拟
        
        Args:
            strategy_classes (List[type]): 策略类列表
            initial_distribution (List[float], optional): 初始分布比例
        
        Returns:
            EvolutionResult: 演化结果
        """
        population = self._initialize_population(strategy_classes, initial_distribution)
        
        history = []
        cooperation_rate_over_time = []
        
        for gen in range(self.generations):
            self._calculate_fitness(population)
            
            distribution = self._get_distribution(population)
            history.append({
                'generation': gen + 1,
                'distribution': distribution
            })
            
            coop_rate = self._get_cooperation_rate(population)
            cooperation_rate_over_time.append(coop_rate)
            
            population = self._replicate(population, strategy_classes)
        
        final_distribution = self._get_distribution(population)
        
        return EvolutionResult(
            generations=self.generations,
            history=history,
            final_distribution=final_distribution,
            cooperation_rate_over_time=cooperation_rate_over_time
        )


class InvasionAnalysis:
    """入侵分析
    
    分析一个策略能否入侵另一个策略的种群。
    
    Example:
        >>> from strategies.basic import AlwaysDefect
        >>> from strategies.reciprocal import TitForTat
        >>> analysis = InvasionAnalysis()
        >>> result = analysis.analyze(AlwaysDefect, TitForTat, invader_fraction=0.1)
    """
    
    def __init__(
        self,
        population_size: int = 100,
        rounds_per_generation: int = 50,
        generations: int = 200
    ):
        self.population_size = population_size
        self.rounds_per_generation = rounds_per_generation
        self.generations = generations
    
    def analyze(
        self,
        resident_strategy: type,
        invader_strategy: type,
        invader_fraction: float = 0.1
    ) -> Dict:
        """
        分析入侵
        
        Args:
            resident_strategy (type): 原住策略类
            invader_strategy (type): 入侵者策略类
            invader_fraction (float): 入侵者初始比例
        
        Returns:
            Dict: 分析结果
        """
        evolution = Evolution(
            population_size=self.population_size,
            rounds_per_generation=self.rounds_per_generation,
            generations=self.generations,
            mutation_rate=0.0
        )
        
        result = evolution.run(
            [resident_strategy, invader_strategy],
            [1 - invader_fraction, invader_fraction]
        )
        
        final_dist = result.final_distribution
        invader_name = invader_strategy().name
        
        invader_final = final_dist.get(invader_name, 0.0)
        
        return {
            'resident_strategy': resident_strategy().name,
            'invader_strategy': invader_name,
            'initial_invader_fraction': invader_fraction,
            'final_invader_fraction': invader_final,
            'invasion_successful': invader_final > invader_fraction,
            'history': result.history
        }


class MoranProcess:
    """Moran过程
    
    有限种群的随机演化模型。
    
    Example:
        >>> moran = MoranProcess(population_size=50)
        >>> result = moran.run([AlwaysCooperate, AlwaysDefect], [0.5, 0.5])
    """
    
    def __init__(
        self,
        population_size: int = 100,
        rounds_per_match: int = 50,
        selection_strength: float = 1.0
    ):
        self.population_size = population_size
        self.rounds_per_match = rounds_per_match
        self.selection_strength = selection_strength
    
    def run(
        self,
        strategy_classes: List[type],
        initial_counts: List[int]
    ) -> Dict:
        """
        运行Moran过程
        
        Args:
            strategy_classes (List[type]): 策略类列表
            initial_counts (List[int]): 各策略初始数量
        
        Returns:
            Dict: 结果
        """
        population = []
        for strategy_class, count in zip(strategy_classes, initial_counts):
            for _ in range(count):
                population.append(strategy_class())
        
        history = []
        fixation = False
        generations = 0
        max_generations = 10000
        
        while not fixation and generations < max_generations:
            generations += 1
            
            counts = {}
            for s in population:
                counts[s.name] = counts.get(s.name, 0) + 1
            history.append(counts.copy())
            
            if len(counts) == 1:
                fixation = True
                break
            
            fitness = []
            game = RepeatedGame(rounds=self.rounds_per_match)
            
            for i, s1 in enumerate(population):
                total = 0
                for j, s2 in enumerate(population):
                    if i != j:
                        result = game.play(s1, s2)
                        total += result.total_payoff1
                fitness.append(total)
            
            min_fit = min(fitness)
            max_fit = max(fitness)
            if max_fit > min_fit:
                normalized_fitness = [(f - min_fit) / (max_fit - min_fit) * self.selection_strength + 1 for f in fitness]
            else:
                normalized_fitness = [1.0] * len(fitness)
            
            total_fit = sum(normalized_fitness)
            r = random.random() * total_fit
            cumulative = 0
            reproducing_idx = 0
            for i, f in enumerate(normalized_fitness):
                cumulative += f
                if r <= cumulative:
                    reproducing_idx = i
                    break
            
            dying_idx = random.randint(0, self.population_size - 1)
            
            population[dying_idx] = type(population[reproducing_idx])()
        
        final_strategy = population[0].name if population else None
        
        return {
            'fixation': fixation,
            'generations': generations,
            'final_strategy': final_strategy,
            'history': history
        }
