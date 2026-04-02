"""
囚徒困境空间/网络博弈引擎模块

该模块实现了空间结构和网络拓扑的博弈模拟，包括：
- 二维网格空间博弈
- 多种邻域定义
- 网络拓扑支持
- 空间策略更新规则
"""

import random
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple, Callable
import numpy as np
from enum import Enum

try:
    import networkx as nx
    HAS_NETWORKX = True
except ImportError:
    HAS_NETWORKX = False

from core.payoff import PayoffMatrix, COOPERATE, DEFECT
from core.strategy import Strategy


class NeighborhoodType(Enum):
    """邻域类型"""
    VON_NEUMANN = "von_neumann"
    MOORE = "moore"


class NetworkType(Enum):
    """网络类型"""
    GRID = "grid"
    RANDOM = "random"
    SMALL_WORLD = "small_world"
    SCALE_FREE = "scale_free"


@dataclass
class SpatialAgent:
    """空间博弈中的Agent"""
    position: Tuple[int, int]
    strategy: Strategy
    score: float = 0.0
    is_cooperator: bool = True
    
    def __post_init__(self):
        self.strategy_class = type(self.strategy)


@dataclass
class SpatialGameResult:
    """空间博弈结果"""
    generations: int
    history: List[np.ndarray]
    cooperation_rate_over_time: List[float]
    final_grid: np.ndarray
    
    def to_dict(self) -> Dict:
        return {
            'generations': self.generations,
            'history': [g.tolist() for g in self.history],
            'cooperation_rate_over_time': self.cooperation_rate_over_time,
            'final_grid': self.final_grid.tolist()
        }


class SpatialGame:
    """空间博弈引擎
    
    实现二维网格上的空间博弈。
    
    Attributes:
        grid_size (int): 网格尺寸 L (LxL)
        neighborhood_type (NeighborhoodType): 邻域类型
        payoff_matrix (PayoffMatrix): 收益矩阵
        periodic_boundary (bool): 是否使用周期性边界
    
    Example:
        >>> game = SpatialGame(grid_size=50, neighborhood_type=NeighborhoodType.MOORE)
        >>> result = game.run(generations=200, initial_cooperation_rate=0.5)
    """
    
    def __init__(
        self,
        grid_size: int = 50,
        neighborhood_type: NeighborhoodType = NeighborhoodType.MOORE,
        payoff_matrix: Optional[PayoffMatrix] = None,
        periodic_boundary: bool = True
    ):
        """
        初始化空间博弈引擎
        
        Args:
            grid_size (int): 网格尺寸，默认50
            neighborhood_type (NeighborhoodType): 邻域类型
            payoff_matrix (PayoffMatrix, optional): 收益矩阵
            periodic_boundary (bool): 是否使用周期性边界
        """
        self.grid_size = grid_size
        self.neighborhood_type = neighborhood_type
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
        self.periodic_boundary = periodic_boundary
        self.grid = None
        self.agents = {}
    
    def _get_neighbors(self, x: int, y: int) -> List[Tuple[int, int]]:
        """获取邻居坐标"""
        neighbors = []
        
        if self.neighborhood_type == NeighborhoodType.VON_NEUMANN:
            offsets = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        else:
            offsets = [
                (-1, -1), (-1, 0), (-1, 1),
                (0, -1), (0, 1),
                (1, -1), (1, 0), (1, 1)
            ]
        
        for dx, dy in offsets:
            nx, ny = x + dx, y + dy
            
            if self.periodic_boundary:
                nx = nx % self.grid_size
                ny = ny % self.grid_size
                neighbors.append((nx, ny))
            else:
                if 0 <= nx < self.grid_size and 0 <= ny < self.grid_size:
                    neighbors.append((nx, ny))
        
        return neighbors
    
    def _initialize_grid(
        self,
        initial_cooperation_rate: float = 0.5,
        cooperator_strategy: type = None,
        defector_strategy: type = None
    ) -> None:
        """初始化网格"""
        from strategies.basic import AlwaysCooperate, AlwaysDefect
        
        cooperator_strategy = cooperator_strategy or AlwaysCooperate
        defector_strategy = defector_strategy or AlwaysDefect
        
        self.grid = np.zeros((self.grid_size, self.grid_size), dtype=int)
        self.agents = {}
        
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                is_cooperator = random.random() < initial_cooperation_rate
                strategy = cooperator_strategy() if is_cooperator else defector_strategy()
                
                self.agents[(x, y)] = SpatialAgent(
                    position=(x, y),
                    strategy=strategy,
                    is_cooperator=is_cooperator
                )
                self.grid[x, y] = 1 if is_cooperator else 0
    
    def _play_round(self) -> None:
        """执行一轮博弈"""
        for pos, agent in self.agents.items():
            agent.score = 0.0
            agent.strategy.reset()
        
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                agent = self.agents[(x, y)]
                neighbors = self._get_neighbors(x, y)
                
                for nx, ny in neighbors:
                    neighbor = self.agents[(nx, ny)]
                    
                    action1 = agent.strategy.choose()
                    action2 = neighbor.strategy.choose()
                    
                    payoff1, _ = self.payoff_matrix.get_payoff(action1, action2)
                    agent.score += payoff1
                    
                    agent.strategy.update(action1, action2)
    
    def _update_strategies(self) -> None:
        """更新策略（模仿最高收益邻居）"""
        new_grid = self.grid.copy()
        
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                agent = self.agents[(x, y)]
                neighbors = self._get_neighbors(x, y)
                
                best_score = agent.score
                best_is_cooperator = agent.is_cooperator
                
                for nx, ny in neighbors:
                    neighbor = self.agents[(nx, ny)]
                    if neighbor.score > best_score:
                        best_score = neighbor.score
                        best_is_cooperator = neighbor.is_cooperator
                
                new_grid[x, y] = 1 if best_is_cooperator else 0
        
        self.grid = new_grid
        
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                self.agents[(x, y)].is_cooperator = bool(self.grid[x, y])
    
    def run(
        self,
        generations: int = 200,
        initial_cooperation_rate: float = 0.5
    ) -> SpatialGameResult:
        """
        运行空间博弈
        
        Args:
            generations (int): 世代数
            initial_cooperation_rate (float): 初始合作率
        
        Returns:
            SpatialGameResult: 模拟结果
        """
        self._initialize_grid(initial_cooperation_rate)
        
        history = [self.grid.copy()]
        cooperation_rate_over_time = [np.mean(self.grid)]
        
        for gen in range(generations):
            self._play_round()
            self._update_strategies()
            
            history.append(self.grid.copy())
            cooperation_rate_over_time.append(np.mean(self.grid))
        
        return SpatialGameResult(
            generations=generations,
            history=history,
            cooperation_rate_over_time=cooperation_rate_over_time,
            final_grid=self.grid.copy()
        )


class NetworkGame:
    """网络博弈引擎
    
    在复杂网络上进行博弈模拟。
    
    Example:
        >>> game = NetworkGame(network_type=NetworkType.SMALL_WORLD)
        >>> result = game.run(generations=200)
    """
    
    def __init__(
        self,
        network_type: NetworkType = NetworkType.GRID,
        num_nodes: int = 2500,
        payoff_matrix: Optional[PayoffMatrix] = None,
        **network_params
    ):
        if not HAS_NETWORKX:
            raise ImportError("NetworkGame 需要 networkx 库")
        
        self.network_type = network_type
        self.num_nodes = num_nodes
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
        self.network_params = network_params
        self.graph = None
        self.node_strategies = {}
    
    def _create_network(self) -> None:
        """创建网络"""
        if self.network_type == NetworkType.GRID:
            side = int(np.sqrt(self.num_nodes))
            self.graph = nx.grid_2d_graph(side, side, periodic=True)
            self.graph = nx.convert_node_labels_to_integers(self.graph)
        
        elif self.network_type == NetworkType.RANDOM:
            p = self.network_params.get('edge_prob', 0.1)
            self.graph = nx.erdos_renyi_graph(self.num_nodes, p)
        
        elif self.network_type == NetworkType.SMALL_WORLD:
            k = self.network_params.get('k', 4)
            p = self.network_params.get('rewire_prob', 0.3)
            self.graph = nx.watts_strogatz_graph(self.num_nodes, k, p)
        
        elif self.network_type == NetworkType.SCALE_FREE:
            m = self.network_params.get('m', 2)
            self.graph = nx.barabasi_albert_graph(self.num_nodes, m)
    
    def _initialize_strategies(self, initial_cooperation_rate: float = 0.5) -> None:
        """初始化策略"""
        from strategies.basic import AlwaysCooperate, AlwaysDefect
        
        for node in self.graph.nodes():
            is_cooperator = random.random() < initial_cooperation_rate
            self.node_strategies[node] = {
                'is_cooperator': is_cooperator,
                'score': 0.0
            }
    
    def _play_round(self) -> None:
        """执行一轮博弈"""
        for node in self.graph.nodes():
            self.node_strategies[node]['score'] = 0.0
        
        for node in self.graph.nodes():
            is_coop1 = self.node_strategies[node]['is_cooperator']
            action1 = COOPERATE if is_coop1 else DEFECT
            
            for neighbor in self.graph.neighbors(node):
                is_coop2 = self.node_strategies[neighbor]['is_cooperator']
                action2 = COOPERATE if is_coop2 else DEFECT
                
                payoff1, _ = self.payoff_matrix.get_payoff(action1, action2)
                self.node_strategies[node]['score'] += payoff1
    
    def _update_strategies(self) -> None:
        """更新策略"""
        new_strategies = {}
        
        for node in self.graph.nodes():
            best_score = self.node_strategies[node]['score']
            best_is_cooperator = self.node_strategies[node]['is_cooperator']
            
            for neighbor in self.graph.neighbors(node):
                neighbor_score = self.node_strategies[neighbor]['score']
                if neighbor_score > best_score:
                    best_score = neighbor_score
                    best_is_cooperator = self.node_strategies[neighbor]['is_cooperator']
            
            new_strategies[node] = {
                'is_cooperator': best_is_cooperator,
                'score': 0.0
            }
        
        self.node_strategies = new_strategies
    
    def run(
        self,
        generations: int = 200,
        initial_cooperation_rate: float = 0.5
    ) -> Dict:
        """
        运行网络博弈
        
        Args:
            generations (int): 世代数
            initial_cooperation_rate (float): 初始合作率
        
        Returns:
            Dict: 模拟结果
        """
        self._create_network()
        self._initialize_strategies(initial_cooperation_rate)
        
        cooperation_history = []
        
        for gen in range(generations):
            self._play_round()
            self._update_strategies()
            
            coop_rate = sum(1 for s in self.node_strategies.values() if s['is_cooperator']) / self.num_nodes
            cooperation_history.append(coop_rate)
        
        return {
            'generations': generations,
            'cooperation_history': cooperation_history,
            'final_cooperation_rate': cooperation_history[-1] if cooperation_history else 0,
            'network_type': self.network_type.value
        }
