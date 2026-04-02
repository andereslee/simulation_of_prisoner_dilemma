"""
Phase 3 示例：策略锦标赛

该示例展示策略锦标赛的功能：
1. 循环锦标赛
2. 噪声机制
3. 锦标赛排行榜和对阵热力图
"""

import sys
sys.path.insert(0, '.')

from core.tournament import Tournament, StrategyRegistry
from strategies.basic import AlwaysCooperate, AlwaysDefect, Random
from strategies.reciprocal import TitForTat, GenerousTitForTat, SuspiciousTitForTat, TitForTwoTats
from strategies.exploitative import Grudger, Joss
from viz.plots import plot_tournament_results, plot_match_heatmap
import numpy as np


def example_basic_tournament():
    """示例：基础锦标赛"""
    print("=" * 60)
    print("示例 1：基础循环锦标赛")
    print("=" * 60)
    
    strategies = [
        AlwaysCooperate(),
        AlwaysDefect(),
        TitForTat(),
        GenerousTitForTat(),
        Grudger(),
        Random(),
    ]
    
    tournament = Tournament(rounds=100)
    result = tournament.run(strategies)
    
    print("\n锦标赛排行榜：")
    print(f"{'排名':<6} {'策略':<20} {'总分':>10}")
    print("-" * 40)
    for r in result.rankings:
        print(f"{r['rank']:<6} {r['strategy']:<20} {r['score']:>10.1f}")
    
    print(f"\n总比赛场次: {result.total_matches}")


def example_tournament_with_noise():
    """示例：带噪声的锦标赛"""
    print("\n" + "=" * 60)
    print("示例 2：带噪声的锦标赛 (噪声率=5%)")
    print("=" * 60)
    
    strategies = [
        TitForTat(),
        GenerousTitForTat(),
        AlwaysDefect(),
        Random(),
    ]
    
    tournament_no_noise = Tournament(rounds=100, noise=0.0)
    result_no_noise = tournament_no_noise.run(strategies)
    
    tournament_with_noise = Tournament(rounds=100, noise=0.05)
    result_with_noise = tournament_with_noise.run(strategies)
    
    print("\n无噪声排行榜：")
    for r in result_no_noise.rankings:
        print(f"  {r['rank']}. {r['strategy']}: {r['score']:.1f}")
    
    print("\n有噪声排行榜 (5%噪声)：")
    for r in result_with_noise.rankings:
        print(f"  {r['rank']}. {r['strategy']}: {r['score']:.1f}")


def example_extended_tournament():
    """示例：扩展策略锦标赛"""
    print("\n" + "=" * 60)
    print("示例 3：扩展策略锦标赛")
    print("=" * 60)
    
    strategies = [
        AlwaysCooperate(),
        AlwaysDefect(),
        Random(),
        TitForTat(),
        GenerousTitForTat(),
        SuspiciousTitForTat(),
        TitForTwoTats(),
        Grudger(),
        Joss(),
    ]
    
    tournament = Tournament(rounds=100)
    result = tournament.run(strategies, repetitions=5)
    
    print("\n锦标赛排行榜 (5次重复取平均)：")
    print(f"{'排名':<6} {'策略':<20} {'平均分':>10}")
    print("-" * 40)
    for r in result.rankings:
        print(f"{r['rank']:<6} {r['strategy']:<20} {r['score']:>10.1f}")


def example_visualization():
    """示例：锦标赛可视化"""
    print("\n" + "=" * 60)
    print("示例 4：锦标赛可视化")
    print("=" * 60)
    
    strategies = [
        AlwaysCooperate(),
        AlwaysDefect(),
        TitForTat(),
        GenerousTitForTat(),
        Grudger(),
    ]
    
    tournament = Tournament(rounds=100)
    result = tournament.run(strategies)
    
    try:
        scores_dict = {r['strategy']: r['score'] for r in result.rankings}
        plot_tournament_results(scores_dict, save_path="data/exports/tournament_results.png")
        print("\n锦标赛排行榜已保存至: data/exports/tournament_results.png")
        
        plot_match_heatmap(
            result.match_matrix,
            result.strategy_names,
            save_path="data/exports/match_heatmap.png"
        )
        print("对阵热力图已保存至: data/exports/match_heatmap.png")
    except Exception as e:
        print(f"\n可视化保存失败: {e}")


def example_strategy_registry():
    """示例：策略注册器"""
    print("\n" + "=" * 60)
    print("示例 5：策略注册器")
    print("=" * 60)
    
    StrategyRegistry.clear()
    
    StrategyRegistry.register(AlwaysCooperate)
    StrategyRegistry.register(AlwaysDefect)
    StrategyRegistry.register(TitForTat)
    
    print("\n已注册策略：")
    for name in StrategyRegistry.list_names():
        print(f"  - {name}")
    
    strategy_class = StrategyRegistry.get("以牙还牙")
    if strategy_class:
        print(f"\n获取策略 '以牙还牙': {strategy_class}")


def main():
    """运行所有示例"""
    example_basic_tournament()
    example_tournament_with_noise()
    example_extended_tournament()
    example_visualization()
    example_strategy_registry()
    
    print("\n" + "=" * 60)
    print("Phase 3 示例运行完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
