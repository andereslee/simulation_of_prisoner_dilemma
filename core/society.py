"""
囚徒困境人工社会仿真引擎模块

该模块实现了基于 Epstein & Axtell (1996) 的人工社会仿真，包括：
- 资源景观（Sugarscape风格）
- Agent属性模型
- 移动、博弈、繁殖、学习机制
"""

import random
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple
import numpy as np
from core.payoff import PayoffMatrix, COOPERATE, DEFECT
from core.strategy import Strategy


@dataclass
class SocietyAgent:
    """人工社会中的Agent"""
    id: int
    position: Tuple[int, int]
    strategy: Strategy
    wealth: float = 10.0
    vision: int = 3
    metabolism: float = 1.0
    age: int = 0
    max_age: int = 100
    is_alive: bool = True
    
    def __post_init__(self):
        self.strategy_class = type(self.strategy)
        self.initial_wealth = self.wealth


@dataclass
class SocietyResult:
    """人工社会仿真结果"""
    steps: int
    population_history: List[int]
    wealth_history: List[float]
    cooperation_history: List[float]
    gini_history: List[float]
    final_agents: List[Dict]
    
    def to_dict(self) -> Dict:
        return {
            'steps': self.steps,
            'population_history': self.population_history,
            'wealth_history': self.wealth_history,
            'cooperation_history': self.cooperation_history,
            'gini_history': self.gini_history,
            'final_agents': self.final_agents
        }


class ResourceLandscape:
    """资源景观
    
    实现类似 Sugarscape 的可再生资源景观。
    """
    
    def __init__(
        self,
        size: int = 50,
        max_resource: float = 10.0,
        growth_rate: float = 1.0,
        num_peaks: int = 2
    ):
        """
        初始化资源景观
        
        Args:
            size (int): 景观尺寸
            max_resource (float): 最大资源量
            growth_rate (float): 资源增长率
            num_peaks (int): 资源峰值数量
        """
        self.size = size
        self.max_resource = max_resource
        self.growth_rate = growth_rate
        self.grid = np.zeros((size, size))
        
        self._generate_landscape(num_peaks)
    
    def _generate_landscape(self, num_peaks: int) -> None:
        """生成资源景观"""
        peaks = []
        for _ in range(num_peaks):
            x = random.randint(self.size // 4, 3 * self.size // 4)
            y = random.randint(self.size // 4, 3 * self.size // 4)
            peaks.append((x, y))
        
        for i in range(self.size):
            for j in range(self.size):
                min_dist = min(
                    np.sqrt((i - px)**2 + (j - py)**2)
                    for px, py in peaks
                )
                self.grid[i, j] = max(0, self.max_resource - min_dist * 0.5)
    
    def harvest(self, x: int, y: int, amount: float) -> float:
        """采集资源"""
        actual = min(amount, self.grid[x, y])
        self.grid[x, y] -= actual
        return actual
    
    def regrow(self) -> None:
        """资源再生"""
        self.grid = np.minimum(self.grid + self.growth_rate, self.max_resource)


class ArtificialSociety:
    """人工社会仿真引擎
    
    实现包含资源、移动、博弈、繁殖、学习的人工社会。
    
    Attributes:
        grid_size (int): 空间尺寸
        initial_population (int): 初始人口
        payoff_matrix (PayoffMatrix): 收益矩阵
    
    Example:
        >>> society = ArtificialSociety(grid_size=50, initial_population=500)
        >>> result = society.run(steps=500)
    """
    
    def __init__(
        self,
        grid_size: int = 50,
        initial_population: int = 500,
        payoff_matrix: Optional[PayoffMatrix] = None,
        wealth_threshold_reproduce: float = 20.0,
        learning_prob: float = 0.1
    ):
        """
        初始化人工社会
        
        Args:
            grid_size (int): 空间尺寸
            initial_population (int): 初始人口
            payoff_matrix (PayoffMatrix, optional): 收益矩阵
            wealth_threshold_reproduce (float): 繁殖财富阈值
            learning_prob (float): 学习概率
        """
        self.grid_size = grid_size
        self.initial_population = initial_population
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
        self.wealth_threshold_reproduce = wealth_threshold_reproduce
        self.learning_prob = learning_prob
        
        self.landscape = None
        self.agents = []
        self.occupied = set()
        self.next_agent_id = 0
    
    def _initialize(self, strategy_classes: List[type] = None) -> None:
        """初始化社会"""
        from strategies.basic import AlwaysCooperate, AlwaysDefect
        from strategies.reciprocal import TitForTat
        
        if strategy_classes is None:
            strategy_classes = [AlwaysCooperate, AlwaysDefect, TitForTat]
        
        self.landscape = ResourceLandscape(self.grid_size)
        self.agents = []
        self.occupied = set()
        self.next_agent_id = 0
        
        for _ in range(self.initial_population):
            strategy_class = random.choice(strategy_classes)
            self._create_agent(strategy_class)
    
    def _create_agent(
        self,
        strategy_class: type,
        position: Tuple[int, int] = None,
        parent_wealth: float = None
    ) -> Optional[SocietyAgent]:
        """创建新Agent"""
        if position is None:
            attempts = 0
            while attempts < 100:
                x = random.randint(0, self.grid_size - 1)
                y = random.randint(0, self.grid_size - 1)
                if (x, y) not in self.occupied:
                    position = (x, y)
                    break
                attempts += 1
            
            if position is None:
                return None
        
        agent = SocietyAgent(
            id=self.next_agent_id,
            position=position,
            strategy=strategy_class(),
            wealth=parent_wealth or 10.0,
            vision=random.randint(1, 6),
            metabolism=random.uniform(0.5, 2.0),
            max_age=random.randint(60, 100)
        )
        
        self.next_agent_id += 1
        self.agents.append(agent)
        self.occupied.add(position)
        
        return agent
    
    def _move_agent(self, agent: SocietyAgent) -> None:
        """移动Agent"""
        best_pos = agent.position
        best_resource = -1
        
        for dx in range(-agent.vision, agent.vision + 1):
            for dy in range(-agent.vision, agent.vision + 1):
                if dx == 0 and dy == 0:
                    continue
                
                nx = (agent.position[0] + dx) % self.grid_size
                ny = (agent.position[1] + dy) % self.grid_size
                
                if (nx, ny) not in self.occupied:
                    resource = self.landscape.grid[nx, ny]
                    if resource > best_resource:
                        best_resource = resource
                        best_pos = (nx, ny)
        
        if best_pos != agent.position:
            self.occupied.remove(agent.position)
            agent.position = best_pos
            self.occupied.add(best_pos)
    
    def _harvest(self, agent: SocietyAgent) -> None:
        """采集资源"""
        x, y = agent.position
        harvested = self.landscape.harvest(x, y, agent.metabolism * 2)
        agent.wealth += harvested
    
    def _play_game(self, agent: SocietyAgent) -> None:
        """与邻居博弈"""
        x, y = agent.position
        neighbors = []
        
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx = (x + dx) % self.grid_size
                ny = (y + dy) % self.grid_size
                if (nx, ny) in self.occupied:
                    neighbors.append((nx, ny))
        
        for nx, ny in neighbors:
            neighbor = next((a for a in self.agents if a.position == (nx, ny)), None)
            if neighbor:
                action1 = agent.strategy.choose()
                action2 = neighbor.strategy.choose()
                
                payoff1, payoff2 = self.payoff_matrix.get_payoff(action1, action2)
                
                agent.wealth += payoff1 * 0.1
                neighbor.wealth += payoff2 * 0.1
                
                agent.strategy.update(action1, action2)
                neighbor.strategy.update(action2, action1)
    
    def _metabolize(self, agent: SocietyAgent) -> None:
        """代谢消耗"""
        agent.wealth -= agent.metabolism
        agent.age += 1
    
    def _die(self, agent: SocietyAgent) -> None:
        """死亡"""
        agent.is_alive = False
        self.occupied.remove(agent.position)
    
    def _reproduce(self, agent: SocietyAgent) -> None:
        """繁殖"""
        if agent.wealth >= self.wealth_threshold_reproduce:
            agent.wealth /= 2
            
            child_strategy = type(agent.strategy)
            
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    nx = (agent.position[0] + dx) % self.grid_size
                    ny = (agent.position[1] + dy) % self.grid_size
                    if (nx, ny) not in self.occupied:
                        self._create_agent(
                            child_strategy,
                            position=(nx, ny),
                            parent_wealth=agent.wealth
                        )
                        return
    
    def _learn(self, agent: SocietyAgent) -> None:
        """学习/模仿"""
        if random.random() > self.learning_prob:
            return
        
        x, y = agent.position
        best_neighbor = None
        best_wealth = agent.wealth
        
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx = (x + dx) % self.grid_size
                ny = (y + dy) % self.grid_size
                neighbor = next((a for a in self.agents if a.position == (nx, ny)), None)
                if neighbor and neighbor.wealth > best_wealth:
                    best_wealth = neighbor.wealth
                    best_neighbor = neighbor
        
        if best_neighbor:
            agent.strategy = type(best_neighbor.strategy)()
    
    def _calculate_gini(self) -> float:
        """计算基尼系数"""
        wealths = [a.wealth for a in self.agents if a.is_alive]
        if not wealths:
            return 0.0
        
        wealths = sorted(wealths)
        n = len(wealths)
        total = sum(wealths)
        
        if total == 0:
            return 0.0
        
        cumulative = 0
        gini_sum = 0
        
        for i, w in enumerate(wealths):
            cumulative += w
            gini_sum += (2 * (i + 1) - n - 1) * w
        
        return gini_sum / (n * total)
    
    def run(
        self,
        steps: int = 500,
        strategy_classes: List[type] = None
    ) -> SocietyResult:
        """
        运行人工社会仿真
        
        Args:
            steps (int): 模拟步数
            strategy_classes (List[type]): 策略类列表
        
        Returns:
            SocietyResult: 仿真结果
        """
        self._initialize(strategy_classes)
        
        population_history = []
        wealth_history = []
        cooperation_history = []
        gini_history = []
        
        for step in range(steps):
            self.landscape.regrow()
            
            random.shuffle(self.agents)
            
            for agent in self.agents:
                if not agent.is_alive:
                    continue
                
                self._move_agent(agent)
                self._harvest(agent)
                self._play_game(agent)
                self._metabolize(agent)
                
                if agent.wealth <= 0 or agent.age >= agent.max_age:
                    self._die(agent)
                else:
                    self._reproduce(agent)
                    self._learn(agent)
            
            self.agents = [a for a in self.agents if a.is_alive]
            
            alive_agents = [a for a in self.agents if a.is_alive]
            population_history.append(len(alive_agents))
            
            if alive_agents:
                wealth_history.append(np.mean([a.wealth for a in alive_agents]))
                
                coop_count = sum(1 for a in alive_agents if '合作' in a.strategy.name or 'Cooperate' in a.strategy.name)
                cooperation_history.append(coop_count / len(alive_agents))
            else:
                wealth_history.append(0)
                cooperation_history.append(0)
            
            gini_history.append(self._calculate_gini())
        
        final_agents = [
            {
                'id': a.id,
                'position': a.position,
                'strategy': a.strategy.name,
                'wealth': a.wealth,
                'age': a.age
            }
            for a in self.agents if a.is_alive
        ]
        
        return SocietyResult(
            steps=steps,
            population_history=population_history,
            wealth_history=wealth_history,
            cooperation_history=cooperation_history,
            gini_history=gini_history,
            final_agents=final_agents
        )
