"""
囚徒困境收益矩阵模块

该模块实现了囚徒困境博弈的收益矩阵，包括：
- 默认收益矩阵（T=5, R=3, P=1, S=0）
- 自定义收益矩阵
- 约束条件校验
- 收益查询功能
"""

import pandas as pd
from typing import Tuple

COOPERATE = 'C'
DEFECT = 'D'


class PayoffMatrix:
    """
    囚徒困境收益矩阵类
    
    收益矩阵定义了两个玩家在不同策略组合下的收益。
    标准囚徒困境的收益满足以下约束：
    - T > R > P > S （诱惑 > 奖励 > 惩罚 > 受害）
    - 2R > T + S （合作的社会最优性）
    
    Attributes:
        T (float): 诱惑收益（Temtation）- 一方合作一方背叛时，背叛者的收益
        R (float): 奖励收益（Reward）- 双方合作时的收益
        P (float): 惩罚收益（Punishment）- 双方背叛时的收益
        S (float): 受害收益（Sucker）- 一方合作一方背叛时，合作者的收益
    
    Example:
        >>> matrix = PayoffMatrix()
        >>> matrix.get_payoff('C', 'D')
        (0, 5)
        >>> matrix.validate()
        True
    """
    
    def __init__(self, T: float = 5, R: float = 3, P: float = 1, S: float = 0):
        """
        初始化收益矩阵
        
        Args:
            T (float): 诱惑收益，默认为5
            R (float): 奖励收益，默认为3
            P (float): 惩罚收益，默认为1
            S (float): 受害收益，默认为0
        
        Raises:
            ValueError: 如果收益参数不满足囚徒困境的约束条件
        """
        self.T = T
        self.R = R
        self.P = P
        self.S = S
        
        self._matrix = {
            (COOPERATE, COOPERATE): (R, R),
            (COOPERATE, DEFECT): (S, T),
            (DEFECT, COOPERATE): (T, S),
            (DEFECT, DEFECT): (P, P)
        }
        
        self.validate()
    
    def validate(self) -> bool:
        """
        校验收益矩阵是否满足囚徒困境的约束条件
        
        约束条件：
        1. T > R > P > S
        2. 2R > T + S
        
        Returns:
            bool: 如果满足约束条件返回True
        
        Raises:
            ValueError: 如果不满足约束条件，抛出包含详细错误信息的异常
        """
        errors = []
        
        if not (self.T > self.R):
            errors.append(f"T({self.T}) 必须大于 R({self.R})")
        
        if not (self.R > self.P):
            errors.append(f"R({self.R}) 必须大于 P({self.P})")
        
        if not (self.P > self.S):
            errors.append(f"P({self.P}) 必须大于 S({self.S})")
        
        if not (2 * self.R > self.T + self.S):
            errors.append(f"2R({2*self.R}) 必须大于 T+S({self.T + self.S})")
        
        if errors:
            raise ValueError("收益矩阵约束条件不满足:\n" + "\n".join(errors))
        
        return True
    
    def get_payoff(self, action1: str, action2: str) -> Tuple[float, float]:
        """
        获取两个玩家的收益
        
        Args:
            action1 (str): 玩家1的行动，'C'表示合作，'D'表示背叛
            action2 (str): 玩家2的行动，'C'表示合作，'D'表示背叛
        
        Returns:
            Tuple[float, float]: 包含两个玩家收益的元组 (玩家1收益, 玩家2收益)
        
        Raises:
            ValueError: 如果行动不是 'C' 或 'D'
        
        Example:
            >>> matrix = PayoffMatrix()
            >>> matrix.get_payoff('C', 'C')
            (3, 3)
            >>> matrix.get_payoff('C', 'D')
            (0, 5)
        """
        if action1 not in (COOPERATE, DEFECT):
            raise ValueError(f"action1 必须是 '{COOPERATE}' 或 '{DEFECT}'，当前为: {action1}")
        
        if action2 not in (COOPERATE, DEFECT):
            raise ValueError(f"action2 必须是 '{COOPERATE}' 或 '{DEFECT}'，当前为: {action2}")
        
        return self._matrix[(action1, action2)]
    
    def to_dataframe(self) -> pd.DataFrame:
        """
        将收益矩阵转换为 pandas DataFrame 格式
        
        Returns:
            pd.DataFrame: 收益矩阵的DataFrame表示
                行索引为玩家1的行动，列索引为玩家2的行动
                每个单元格包含 (玩家1收益, 玩家2收益) 的元组
        
        Example:
            >>> matrix = PayoffMatrix()
            >>> df = matrix.to_dataframe()
            >>> df.loc['C', 'D']
            (0, 5)
        """
        data = {
            COOPERATE: [
                self._matrix[(COOPERATE, COOPERATE)],
                self._matrix[(DEFECT, COOPERATE)]
            ],
            DEFECT: [
                self._matrix[(COOPERATE, DEFECT)],
                self._matrix[(DEFECT, DEFECT)]
            ]
        }
        
        df = pd.DataFrame(data, index=[COOPERATE, DEFECT])
        df.index.name = '玩家1 \\ 玩家2'
        
        return df
    
    def __str__(self) -> str:
        """
        返回收益矩阵的字符串表示
        
        Returns:
            str: 收益矩阵的格式化字符串
        
        Example:
            >>> matrix = PayoffMatrix()
            >>> print(matrix)
            囚徒困境收益矩阵:
            T=5, R=3, P=1, S=0
            
                    C       D
            C   (3, 3)  (0, 5)
            D   (5, 0)  (1, 1)
        """
        header = f"囚徒困境收益矩阵:\nT={self.T}, R={self.R}, P={self.P}, S={self.S}\n\n"
        
        df_str = self.to_dataframe().to_string()
        
        return header + df_str
    
    def __repr__(self) -> str:
        """
        返回收益矩阵的正式字符串表示
        
        Returns:
            str: 可以用于重建对象的字符串表示
        """
        return f"PayoffMatrix(T={self.T}, R={self.R}, P={self.P}, S={self.S})"
