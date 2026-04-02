import random
from core.strategy import Strategy


class AlwaysCooperate(Strategy):
    """始终合作策略。
    
    无论对手如何行为，该策略始终选择合作。
    
    理论背景:
        这是囚徒困境中最简单的策略之一，体现了纯粹的利他主义。
        在单轮博弈中，该策略容易被剥削策略利用。
        但在重复博弈中，它可能促进合作氛围，特别是在与其他合作策略互动时。
        
    特点:
        - 无条件合作
        - 容易被剥削
        - 可能在合作环境中建立信任
    
    Example:
        >>> strategy = AlwaysCooperate()
        >>> strategy.choose()
        'C'
        >>> strategy.choose()
        'C'
    """
    
    name = "Always Cooperate"
    
    def choose(self) -> str:
        """始终返回合作行为。
        
        Returns:
            'C' 表示合作
        """
        return 'C'


class AlwaysDefect(Strategy):
    """始终背叛策略。
    
    无论对手如何行为，该策略始终选择背叛。
    
    理论背景:
        这是囚徒困境中的"理性"策略，在单轮博弈中是纳什均衡。
        在重复博弈中，该策略能最大化对无条件合作者的收益，
        但会错失与互惠策略建立合作的机会。
        
    特点:
        - 无条件背叛
        - 在单轮博弈中占优
        - 在重复博弈中可能错失合作收益
        - 是博弈论中的纳什均衡策略
    
    Example:
        >>> strategy = AlwaysDefect()
        >>> strategy.choose()
        'D'
        >>> strategy.choose()
        'D'
    """
    
    name = "Always Defect"
    
    def choose(self) -> str:
        """始终返回背叛行为。
        
        Returns:
            'D' 表示背叛
        """
        return 'D'


class Random(Strategy):
    """随机策略。
    
    每轮以50%的概率随机选择合作或背叛。
    
    理论背景:
        随机策略在博弈论中常作为基准策略，用于评估其他策略的表现。
        它模拟了完全不确定的环境，测试策略对随机行为的适应性。
        在演化博弈中，随机策略可以代表缺乏信息或决策能力的情况。
        
    特点:
        - 行为不可预测
        - 平均收益接近博弈的期望值
        - 可作为基准比较其他策略
    
    Example:
        >>> strategy = Random()
        >>> action = strategy.choose()  # 随机返回 'C' 或 'D'
    """
    
    name = "Random"
    
    def choose(self) -> str:
        """以50%概率随机选择合作或背叛。
        
        Returns:
            'C' 或 'D'，各有50%概率
        """
        return random.choice(['C', 'D'])
