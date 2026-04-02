from abc import ABC, abstractmethod


class Strategy(ABC):
    """策略基类，所有自定义策略必须继承此类。
    
    囚徒困境中的策略决定了玩家在每一轮博弈中的行为选择。
    每个策略可以访问自己和对手的历史行为记录，从而做出决策。
    
    Attributes:
        name: 策略名称，用于显示和识别
        history_self: 自己的历史行为列表，每个元素为 'C'（合作）或 'D'（背叛）
        history_opponent: 对手的历史行为列表，每个元素为 'C' 或 'D'
    
    Note:
        'C' 代表合作，'D' 代表背叛
    """
    
    name: str = "Unnamed Strategy"
    
    def __init__(self):
        """初始化策略实例。"""
        self.history_self = []
        self.history_opponent = []
    
    @abstractmethod
    def choose(self) -> str:
        """决定本轮的行为选择。
        
        子类必须实现此方法，根据策略逻辑返回合作或背叛。
        可以访问 self.history_self 和 self.history_opponent 来获取历史信息。
        
        Returns:
            'C' 表示合作，'D' 表示背叛
        """
        pass
    
    def update(self, my_action: str, opponent_action: str):
        """每轮结束后由引擎调用，更新历史记录。
        
        Args:
            my_action: 自己本轮的行为，'C' 或 'D'
            opponent_action: 对手本轮的行为，'C' 或 'D'
        """
        self.history_self.append(my_action)
        self.history_opponent.append(opponent_action)
    
    def reset(self):
        """新对局开始前重置状态。
        
        清空历史记录，使策略可以开始新一轮博弈。
        """
        self.history_self = []
        self.history_opponent = []
