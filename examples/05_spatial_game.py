"""
Phase 5 示例：空间/网络博弈

该示例展示空间和网络博弈的功能：
1. 二维网格空间博弈
2. 不同邻域类型
3. 网络拓扑支持
"""

import sys
sys.path.insert(0, '.')

from core.spatial import SpatialGame, NetworkGame, NeighborhoodType, NetworkType
from viz.plots import plot_spatial_distribution
import numpy as np


def example_spatial_game():
    """示例：基础空间博弈"""
    print("=" * 60)
    print("示例 1：基础空间博弈 (50x50网格)")
    print("=" * 60)
    
    game = SpatialGame(
        grid_size=50,
        neighborhood_type=NeighborhoodType.MOORE,
        periodic_boundary=True
    )
    
    result = game.run(generations=100, initial_cooperation_rate=0.5)
    
    print(f"\n模拟完成！")
    print(f"  世代数: {result.generations}")
    print(f"  初始合作率: {result.cooperation_rate_over_time[0]:.2%}")
    print(f"  最终合作率: {result.cooperation_rate_over_time[-1]:.2%}")
    
    coop_rates = result.cooperation_rate_over_time
    max_coop = max(coop_rates)
    min_coop = min(coop_rates)
    print(f"  最高合作率: {max_coop:.2%}")
    print(f"  最低合作率: {min_coop:.2%}")


def example_neighborhood_comparison():
    """示例：邻域类型对比"""
    print("\n" + "=" * 60)
    print("示例 2：邻域类型对比")
    print("=" * 60)
    
    game_von_neumann = SpatialGame(
        grid_size=30,
        neighborhood_type=NeighborhoodType.VON_NEUMANN
    )
    
    game_moore = SpatialGame(
        grid_size=30,
        neighborhood_type=NeighborhoodType.MOORE
    )
    
    result_vn = game_von_neumann.run(generations=100, initial_cooperation_rate=0.5)
    result_moore = game_moore.run(generations=100, initial_cooperation_rate=0.5)
    
    print("\nVon Neumann邻域 (4邻居)：")
    print(f"  最终合作率: {result_vn.cooperation_rate_over_time[-1]:.2%}")
    
    print("\nMoore邻域 (8邻居)：")
    print(f"  最终合作率: {result_moore.cooperation_rate_over_time[-1]:.2%}")


def example_network_game():
    """示例：网络博弈"""
    print("\n" + "=" * 60)
    print("示例 3：网络博弈")
    print("=" * 60)
    
    try:
        network_types = [
            (NetworkType.GRID, "规则网格"),
            (NetworkType.RANDOM, "随机网络"),
            (NetworkType.SMALL_WORLD, "小世界网络"),
            (NetworkType.SCALE_FREE, "无标度网络"),
        ]
        
        print("\n不同网络拓扑下的合作率：")
        for net_type, name in network_types:
            try:
                game = NetworkGame(
                    network_type=net_type,
                    num_nodes=400
                )
                result = game.run(generations=100, initial_cooperation_rate=0.5)
                print(f"  {name}: {result['final_cooperation_rate']:.2%}")
            except Exception as e:
                print(f"  {name}: 模拟失败 ({e})")
    
    except ImportError:
        print("\n网络博弈需要 networkx 库，请先安装：pip install networkx")


def example_visualization():
    """示例：空间博弈可视化"""
    print("\n" + "=" * 60)
    print("示例 4：空间博弈可视化")
    print("=" * 60)
    
    game = SpatialGame(
        grid_size=50,
        neighborhood_type=NeighborhoodType.MOORE
    )
    
    result = game.run(generations=100, initial_cooperation_rate=0.5)
    
    try:
        plot_spatial_distribution(
            result.final_grid,
            save_path="data/exports/spatial_distribution.png"
        )
        print("\n空间分布热力图已保存至: data/exports/spatial_distribution.png")
    except Exception as e:
        print(f"\n可视化保存失败: {e}")


def example_cooperation_evolution():
    """示例：合作率演化"""
    print("\n" + "=" * 60)
    print("示例 5：合作率演化分析")
    print("=" * 60)
    
    initial_rates = [0.1, 0.3, 0.5, 0.7, 0.9]
    
    print("\n不同初始合作率下的最终合作率：")
    for rate in initial_rates:
        game = SpatialGame(grid_size=30)
        result = game.run(generations=100, initial_cooperation_rate=rate)
        final_rate = result.cooperation_rate_over_time[-1]
        print(f"  初始 {rate:.0%} -> 最终 {final_rate:.2%}")


def main():
    """运行所有示例"""
    example_spatial_game()
    example_neighborhood_comparison()
    example_network_game()
    example_visualization()
    example_cooperation_evolution()
    
    print("\n" + "=" * 60)
    print("Phase 5 示例运行完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
