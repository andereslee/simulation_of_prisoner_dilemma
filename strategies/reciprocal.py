import random
from core.strategy import Strategy


class TitForTat(Strategy):
    """以牙还牙策略。
    
    首轮选择合作，之后复制对手上一轮的行为。
    
    理论背景:
        由 Anatol Rapoport 在 Robert Axelrod 的囚徒困境锦标赛中提出。
        该策略在多次锦标赛中表现优异，被认为是促进合作的最成功策略之一。
        它体现了"友善、报复、宽容、简单"四大原则：
        - 友善：首轮合作，不先背叛
        - 报复：立即惩罚背叛行为
        - 宽容：对手合作后立即恢复合作
        - 简单：策略逻辑清晰易懂
        
    特点:
        - 首轮合作
        - 立即报复背叛
        - 立即原谅合作
        - 策略简单透明
    
    Example:
        >>> strategy = TitForTat()
        >>> strategy.choose()  # 首轮合作
        'C'
        >>> strategy.update('C', 'D')  # 对手背叛
        >>> strategy.choose()  # 复制对手上一轮行为
        'D'
    """
    
    name = "Tit For Tat"
    
    def choose(self) -> str:
        """首轮合作，之后复制对手上一轮行为。
        
        Returns:
            'C' 或 'D'
        """
        if not self.history_opponent:
            return 'C'
        return self.history_opponent[-1]


class GenerousTitForTat(Strategy):
    """宽容的以牙还牙策略。
    
    首轮合作，对手背叛时以一定概率仍然选择合作。
    
    理论背景:
        由 Martin Nowak 和 Karl Sigmund 提出，是对 TitForTat 的改进。
        在存在噪声（误操作）的环境中，TFT 可能陷入无休止的报复循环。
        GTFT 通过偶尔原谅背叛来打破这种循环，促进合作的恢复。
        宽容概率通常设置为 1/3 或根据收益矩阵计算最优值。
        
    特点:
        - 首轮合作
        - 对背叛有一定宽容度
        - 能从报复循环中恢复
        - 在噪声环境中表现更好
    
    Attributes:
        forgiveness_prob: 宽恕概率，对手背叛时仍合作的概率
    
    Example:
        >>> strategy = GenerousTitForTat(forgiveness_prob=0.3)
        >>> strategy.choose()  # 首轮合作
        'C'
        >>> strategy.update('C', 'D')  # 对手背叛
        >>> strategy.choose()  # 有30%概率选择合作
    """
    
    name = "Generous Tit For Tat"
    
    def __init__(self, forgiveness_prob: float = 1/3):
        """初始化宽容的以牙还牙策略。
        
        Args:
            forgiveness_prob: 宽恕概率，默认为1/3
        """
        super().__init__()
        self.forgiveness_prob = forgiveness_prob
    
    def choose(self) -> str:
        """首轮合作，之后根据对手行为和宽容概率决定。
        
        对手合作时选择合作；对手背叛时以 forgiveness_prob 概率选择合作。
        
        Returns:
            'C' 或 'D'
        """
        if not self.history_opponent:
            return 'C'
        
        opponent_last = self.history_opponent[-1]
        if opponent_last == 'C':
            return 'C'
        
        if random.random() < self.forgiveness_prob:
            return 'C'
        return 'D'


class SuspiciousTitForTat(Strategy):
    """怀疑的以牙还牙策略。
    
    首轮背叛，之后复制对手上一轮的行为。
    
    理论背景:
        这是 TFT 的变种，体现了"先发制人"的思想。
        首轮背叛可以测试对手的反应能力，同时避免被剥削策略利用。
        但首轮背叛可能破坏与 TFT 等合作策略建立合作的机会，
        导致双方陷入背叛循环。
        
    特点:
        - 首轮背叛
        - 之后复制对手行为
        - 避免被剥削
        - 可能错失合作机会
    
    Example:
        >>> strategy = SuspiciousTitForTat()
        >>> strategy.choose()  # 首轮背叛
        'D'
        >>> strategy.update('D', 'C')  # 对手合作
        >>> strategy.choose()  # 复制对手上一轮行为
        'C'
    """
    
    name = "Suspicious Tit For Tat"
    
    def choose(self) -> str:
        """首轮背叛，之后复制对手上一轮行为。
        
        Returns:
            'C' 或 'D'
        """
        if not self.history_opponent:
            return 'D'
        return self.history_opponent[-1]


class TitForTwoTats(Strategy):
    """两报还一报策略。
    
    首轮合作，对手连续背叛两轮后才选择背叛。
    
    理论背景:
        这是 TFT 的宽容版本，对背叛行为更加宽容。
        该策略能更好地应对偶尔的背叛（如噪声导致的误操作），
        避免因单次背叛而陷入报复循环。
        但在面对持续背叛的策略时，反应较慢，可能遭受更多损失。
        
    特点:
        - 首轮合作
        - 对单次背叛宽容
        - 只对连续背叛报复
        - 能容忍噪声干扰
    
    Example:
        >>> strategy = TitForTwoTats()
        >>> strategy.choose()  # 首轮合作
        'C'
        >>> strategy.update('C', 'D')  # 对手背叛一次
        >>> strategy.choose()  # 仍然合作
        'C'
        >>> strategy.update('C', 'D')  # 对手连续背叛两次
        >>> strategy.choose()  # 现在报复
        'D'
    """
    
    name = "Tit For Two Tats"
    
    def choose(self) -> str:
        """首轮合作，对手连续背叛两轮后才背叛。
        
        Returns:
            'C' 或 'D'
        """
        if len(self.history_opponent) < 2:
            return 'C'
        
        last_two = self.history_opponent[-2:]
        if last_two == ['D', 'D']:
            return 'D'
        return 'C'
