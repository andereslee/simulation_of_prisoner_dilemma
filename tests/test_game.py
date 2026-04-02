"""
测试博弈引擎模块

该脚本用于验证 Game、RepeatedGame 和 ProbabilisticGame 类的实现。
"""

import pytest
from core.game import Game, RepeatedGame, ProbabilisticGame, GameResult, RepeatedGameResult
from core.payoff import PayoffMatrix, COOPERATE, DEFECT
from strategies.basic import AlwaysCooperate, AlwaysDefect, Random
from strategies.reciprocal import TitForTat
from strategies.exploitative import Grudger


class TestGame:
    """测试单轮博弈"""
    
    def test_single_round_game_creation(self):
        """测试博弈引擎创建"""
        game = Game()
        assert game.payoff_matrix is not None
        assert isinstance(game.payoff_matrix, PayoffMatrix)
    
    def test_single_round_with_custom_payoff(self):
        """测试自定义收益矩阵"""
        custom_matrix = PayoffMatrix(T=6, R=4, P=2, S=0)
        game = Game(payoff_matrix=custom_matrix)
        assert game.payoff_matrix.T == 6
    
    def test_always_cooperate_vs_always_defect(self):
        """测试始终合作 vs 始终背叛"""
        game = Game()
        result = game.play(AlwaysCooperate(), AlwaysDefect())
        
        assert result.action1 == COOPERATE
        assert result.action2 == DEFECT
        assert result.payoff1 == 0  # S = 0
        assert result.payoff2 == 5  # T = 5
    
    def test_both_cooperate(self):
        """测试双方合作"""
        game = Game()
        result = game.play(AlwaysCooperate(), AlwaysCooperate())
        
        assert result.action1 == COOPERATE
        assert result.action2 == COOPERATE
        assert result.payoff1 == 3  # R = 3
        assert result.payoff2 == 3  # R = 3
    
    def test_both_defect(self):
        """测试双方背叛"""
        game = Game()
        result = game.play(AlwaysDefect(), AlwaysDefect())
        
        assert result.action1 == DEFECT
        assert result.action2 == DEFECT
        assert result.payoff1 == 1  # P = 1
        assert result.payoff2 == 1  # P = 1
    
    def test_game_result_to_dict(self):
        """测试结果转换为字典"""
        game = Game()
        result = game.play(AlwaysCooperate(), AlwaysDefect())
        result_dict = result.to_dict()
        
        assert 'action1' in result_dict
        assert 'action2' in result_dict
        assert 'payoff1' in result_dict
        assert 'payoff2' in result_dict


class TestRepeatedGame:
    """测试多轮博弈"""
    
    def test_repeated_game_creation(self):
        """测试多轮博弈引擎创建"""
        game = RepeatedGame(rounds=10)
        assert game.rounds == 10
    
    def test_repeated_game_history(self):
        """测试历史记录"""
        game = RepeatedGame(rounds=5)
        result = game.play(AlwaysCooperate(), AlwaysDefect())
        
        assert len(result.history) == 5
        assert result.rounds == 5
    
    def test_repeated_game_total_payoff(self):
        """测试总收益计算"""
        game = RepeatedGame(rounds=10)
        result = game.play(AlwaysCooperate(), AlwaysDefect())
        
        assert result.total_payoff1 == 0  # 每轮都是 S=0
        assert result.total_payoff2 == 50  # 每轮都是 T=5
    
    def test_cooperation_rate(self):
        """测试合作率计算"""
        game = RepeatedGame(rounds=10)
        result = game.play(AlwaysCooperate(), AlwaysDefect())
        
        assert result.cooperation_rate1 == 1.0  # 始终合作
        assert result.cooperation_rate2 == 0.0  # 始终背叛
    
    def test_tit_for_tat_vs_always_defect(self):
        """测试以牙还牙 vs 始终背叛"""
        game = RepeatedGame(rounds=10)
        result = game.play(TitForTat(), AlwaysDefect())
        
        assert result.history[0]['action1'] == COOPERATE  # 首轮合作
        for i in range(1, 10):
            assert result.history[i]['action1'] == DEFECT  # 之后背叛
    
    def test_strategy_reset_between_games(self):
        """测试策略在博弈间重置"""
        game = RepeatedGame(rounds=5)
        tft = TitForTat()
        
        result1 = game.play(tft, AlwaysDefect())
        assert len(tft.history_self) == 5
        
        result2 = game.play(tft, AlwaysCooperate())
        assert len(tft.history_self) == 5  # 重置后只有5轮


class TestProbabilisticGame:
    """测试概率终止博弈"""
    
    def test_probabilistic_game_creation(self):
        """测试概率终止博弈引擎创建"""
        game = ProbabilisticGame(continuation_prob=0.9)
        assert game.continuation_prob == 0.9
        assert game.discount_factor == 1.0
    
    def test_invalid_continuation_prob(self):
        """测试无效的继续概率"""
        with pytest.raises(ValueError):
            ProbabilisticGame(continuation_prob=1.5)
        with pytest.raises(ValueError):
            ProbabilisticGame(continuation_prob=0)
    
    def test_invalid_discount_factor(self):
        """测试无效的折扣因子"""
        with pytest.raises(ValueError):
            ProbabilisticGame(continuation_prob=0.9, discount_factor=1.5)
    
    def test_probabilistic_game_runs(self):
        """测试概率终止博弈执行"""
        game = ProbabilisticGame(continuation_prob=0.9)
        result = game.play(AlwaysCooperate(), AlwaysCooperate())
        
        assert result.rounds >= 1
        assert len(result.history) == result.rounds
    
    def test_discount_factor_applied(self):
        """测试折扣因子应用"""
        game = ProbabilisticGame(continuation_prob=0.99, discount_factor=0.9)
        result = game.play(AlwaysCooperate(), AlwaysCooperate())
        
        if result.rounds >= 2:
            assert result.history[1]['discounted_payoff1'] < result.history[0]['discounted_payoff1']


class TestGameWithNoise:
    """测试带噪声的博弈"""
    
    def test_game_with_different_strategies(self):
        """测试不同策略组合"""
        game = RepeatedGame(rounds=20)
        
        strategies_pairs = [
            (TitForTat(), TitForTat()),
            (TitForTat(), AlwaysDefect()),
            (AlwaysCooperate(), Grudger()),
        ]
        
        for s1, s2 in strategies_pairs:
            result = game.play(s1, s2)
            assert result.rounds == 20
            assert 0 <= result.cooperation_rate1 <= 1
            assert 0 <= result.cooperation_rate2 <= 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
