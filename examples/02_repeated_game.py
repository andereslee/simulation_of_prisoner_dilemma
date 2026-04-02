"""
Phase 2 示例：多轮博弈

该示例展示有限次重复博弈的功能：
1. 多轮博弈执行
2. 历史记录和统计分析
3. 累计收益曲线可视化
"""

import sys
sys.path.insert(0, '.')

from core.game import RepeatedGame
from strategies.basic import AlwaysCooperate, AlwaysDefect, Random
from strategies.reciprocal import TitForTat, GenerousTitForTat
from strategies.exploitative import Grudger
from viz.plots import plot_cumulative_payoff, plot_action_timeline


def example_repeated_game():
    """示例：多轮博弈基础"""
    print("=" * 60)
    print("示例 1：多轮博弈基础")
    print("=" * 60)
    
    game = RepeatedGame(rounds=20)
    
    print("\n以牙还牙 vs 始终背叛 (20轮)：")
    result = game.play(TitForTat(), AlwaysDefect())
    
    print(f"  总轮次: {result.rounds}")
    print(f"  玩家1总收益: {result.total_payoff1}")
    print(f"  玩家2总收益: {result.total_payoff2}")
    print(f"  玩家1合作率: {result.cooperation_rate1:.2%}")
    print(f"  玩家2合作率: {result.cooperation_rate2:.2%}")
    
    print("\n历史记录 (前10轮)：")
    for h in result.history[:10]:
        print(f"  轮次 {h['round']:2d}: {h['action1']} vs {h['action2']} -> "
              f"({h['payoff1']}, {h['payoff2']}) | 累计: ({h['cumulative_payoff1']}, {h['cumulative_payoff2']})")


def example_strategy_comparison():
    """示例：策略对比"""
    print("\n" + "=" * 60)
    print("示例 2：策略对比 (100轮博弈)")
    print("=" * 60)
    
    game = RepeatedGame(rounds=100)
    
    matches = [
        ("以牙还牙", "始终合作", TitForTat(), AlwaysCooperate()),
        ("以牙还牙", "始终背叛", TitForTat(), AlwaysDefect()),
        ("以牙还牙", "以牙还牙", TitForTat(), TitForTat()),
        ("宽容TFT", "始终背叛", GenerousTitForTat(), AlwaysDefect()),
        ("记仇者", "始终背叛", Grudger(), AlwaysDefect()),
    ]
    
    print("\n策略对战结果：")
    print(f"{'策略1':<12} {'策略2':<12} {'收益1':>8} {'收益2':>8} {'合作率1':>10} {'合作率2':>10}")
    print("-" * 70)
    
    for name1, name2, s1, s2 in matches:
        result = game.play(s1, s2)
        print(f"{name1:<12} {name2:<12} {result.total_payoff1:>8.0f} {result.total_payoff2:>8.0f} "
              f"{result.cooperation_rate1:>10.1%} {result.cooperation_rate2:>10.1%}")


def example_end_game_effect():
    """示例：末端效应观察"""
    print("\n" + "=" * 60)
    print("示例 3：末端效应观察")
    print("=" * 60)
    
    game = RepeatedGame(rounds=20)
    
    print("\n以牙还牙 vs 以牙还牙 (观察最后5轮)：")
    result = game.play(TitForTat(), TitForTat())
    
    print("\n最后5轮行为：")
    for h in result.history[-5:]:
        print(f"  轮次 {h['round']:2d}: {h['action1']} vs {h['action2']}")


def example_visualization():
    """示例：可视化"""
    print("\n" + "=" * 60)
    print("示例 4：多轮博弈可视化")
    print("=" * 60)
    
    game = RepeatedGame(rounds=50)
    
    s1 = TitForTat()
    s2 = AlwaysDefect()
    result = game.play(s1, s2)
    
    try:
        plot_cumulative_payoff(
            result.history, 
            strategy1_name=s1.name,
            strategy2_name=s2.name,
            save_path="data/exports/cumulative_payoff.png"
        )
        print("\n累计收益曲线已保存至: data/exports/cumulative_payoff.png")
        
        plot_action_timeline(
            result.history,
            strategy1_name=s1.name,
            strategy2_name=s2.name,
            save_path="data/exports/action_timeline.png"
        )
        print("行为时间线已保存至: data/exports/action_timeline.png")
    except Exception as e:
        print(f"\n可视化保存失败: {e}")


def main():
    """运行所有示例"""
    example_repeated_game()
    example_strategy_comparison()
    example_end_game_effect()
    example_visualization()
    
    print("\n" + "=" * 60)
    print("Phase 2 示例运行完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
