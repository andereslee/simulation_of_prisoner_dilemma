"""
Phase 1 示例：单轮博弈

该示例展示囚徒困境模拟系统的基本功能：
1. 创建收益矩阵
2. 执行单轮博弈
3. 可视化收益矩阵
"""

import sys
sys.path.insert(0, '.')

from core.payoff import PayoffMatrix, COOPERATE, DEFECT
from core.game import Game, RepeatedGame
from strategies.basic import AlwaysCooperate, AlwaysDefect, Random
from strategies.reciprocal import TitForTat
from strategies.exploitative import Grudger
from viz.plots import plot_payoff_matrix


def example_single_round():
    """示例：单轮博弈"""
    print("=" * 60)
    print("示例 1：单轮博弈")
    print("=" * 60)
    
    game = Game()
    
    strategy_pairs = [
        ("始终合作 vs 始终背叛", AlwaysCooperate(), AlwaysDefect()),
        ("始终合作 vs 始终合作", AlwaysCooperate(), AlwaysCooperate()),
        ("始终背叛 vs 始终背叛", AlwaysDefect(), AlwaysDefect()),
        ("以牙还牙 vs 始终背叛", TitForTat(), AlwaysDefect()),
    ]
    
    for name, s1, s2 in strategy_pairs:
        s1.reset()
        s2.reset()
        result = game.play(s1, s2)
        print(f"\n{name}:")
        print(f"  玩家1 ({s1.name}): {result.action1} -> 收益 {result.payoff1}")
        print(f"  玩家2 ({s2.name}): {result.action2} -> 收益 {result.payoff2}")


def example_payoff_matrix():
    """示例：收益矩阵"""
    print("\n" + "=" * 60)
    print("示例 2：收益矩阵")
    print("=" * 60)
    
    matrix = PayoffMatrix()
    print("\n默认收益矩阵：")
    print(matrix)
    
    print("\n收益矩阵 DataFrame：")
    print(matrix.to_dataframe())
    
    print("\n自定义收益矩阵 (T=6, R=4, P=2, S=0)：")
    custom_matrix = PayoffMatrix(T=6, R=4, P=2, S=0)
    print(custom_matrix)


def example_repeated_game():
    """示例：多轮博弈"""
    print("\n" + "=" * 60)
    print("示例 3：多轮博弈 (10轮)")
    print("=" * 60)
    
    game = RepeatedGame(rounds=10)
    
    print("\n以牙还牙 vs 始终背叛：")
    result = game.play(TitForTat(), AlwaysDefect())
    print(f"  总轮次: {result.rounds}")
    print(f"  玩家1总收益: {result.total_payoff1}")
    print(f"  玩家2总收益: {result.total_payoff2}")
    print(f"  玩家1合作率: {result.cooperation_rate1:.2%}")
    print(f"  玩家2合作率: {result.cooperation_rate2:.2%}")
    
    print("\n历史记录 (前5轮)：")
    for h in result.history[:5]:
        print(f"  轮次 {h['round']}: {h['action1']} vs {h['action2']} -> ({h['payoff1']}, {h['payoff2']})")


def example_strategy_comparison():
    """示例：策略对比"""
    print("\n" + "=" * 60)
    print("示例 4：策略对比 (50轮博弈)")
    print("=" * 60)
    
    game = RepeatedGame(rounds=50)
    
    strategies = [
        ("始终合作", AlwaysCooperate()),
        ("始终背叛", AlwaysDefect()),
        ("以牙还牙", TitForTat()),
        ("记仇者", Grudger()),
    ]
    
    results_table = []
    
    for i, (name1, s1) in enumerate(strategies):
        row = [name1]
        for j, (name2, s2) in enumerate(strategies):
            if i == j:
                row.append("-")
            else:
                result = game.play(s1, s2)
                row.append(f"{result.total_payoff1:.0f}/{result.total_payoff2:.0f}")
        results_table.append(row)
    
    print("\n策略对战表 (玩家1收益/玩家2收益)：")
    header = ["策略"] + [name for name, _ in strategies]
    print(f"{'策略':<12}", end="")
    for name in [name for name, _ in strategies]:
        print(f"{name:<12}", end="")
    print()
    print("-" * 60)
    
    for row in results_table:
        print(f"{row[0]:<12}", end="")
        for val in row[1:]:
            print(f"{val:<12}", end="")
        print()


def example_visualization():
    """示例：可视化"""
    print("\n" + "=" * 60)
    print("示例 5：收益矩阵可视化")
    print("=" * 60)
    
    matrix = PayoffMatrix()
    
    try:
        fig = plot_payoff_matrix(matrix, save_path="data/exports/payoff_matrix.png")
        print("\n收益矩阵热力图已保存至: data/exports/payoff_matrix.png")
    except Exception as e:
        print(f"\n可视化保存失败: {e}")
        print("请确保已安装 matplotlib 和 seaborn")


def main():
    """运行所有示例"""
    example_single_round()
    example_payoff_matrix()
    example_repeated_game()
    example_strategy_comparison()
    example_visualization()
    
    print("\n" + "=" * 60)
    print("Phase 1 示例运行完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
