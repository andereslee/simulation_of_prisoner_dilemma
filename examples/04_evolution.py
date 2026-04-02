"""
Phase 4 示例：演化博弈

该示例展示演化博弈的功能：
1. 复制动态
2. 突变机制
3. 入侵分析
"""

import sys
sys.path.insert(0, '.')

from core.evolution import Evolution, InvasionAnalysis, MoranProcess
from strategies.basic import AlwaysCooperate, AlwaysDefect
from strategies.reciprocal import TitForTat, GenerousTitForTat
from viz.plots import plot_evolution


def example_basic_evolution():
    """示例：基础演化模拟"""
    print("=" * 60)
    print("示例 1：基础演化模拟")
    print("=" * 60)
    
    evolution = Evolution(
        population_size=100,
        rounds_per_generation=50,
        generations=200,
        mutation_rate=0.01
    )
    
    strategy_classes = [AlwaysCooperate, AlwaysDefect, TitForTat]
    
    result = evolution.run(strategy_classes, initial_distribution=[0.33, 0.33, 0.34])
    
    print("\n最终策略分布：")
    for strategy, proportion in result.final_distribution.items():
        print(f"  {strategy}: {proportion:.2%}")
    
    print(f"\n最终合作率: {result.cooperation_rate_over_time[-1]:.2%}")


def example_evolution_with_mutation():
    """示例：带突变的演化"""
    print("\n" + "=" * 60)
    print("示例 2：带突变的演化")
    print("=" * 60)
    
    evolution_no_mutation = Evolution(
        population_size=100,
        generations=300,
        mutation_rate=0.0
    )
    
    evolution_with_mutation = Evolution(
        population_size=100,
        generations=300,
        mutation_rate=0.05
    )
    
    strategy_classes = [AlwaysCooperate, AlwaysDefect, TitForTat]
    
    result_no_mutation = evolution_no_mutation.run(strategy_classes)
    result_with_mutation = evolution_with_mutation.run(strategy_classes)
    
    print("\n无突变最终分布：")
    for strategy, proportion in result_no_mutation.final_distribution.items():
        print(f"  {strategy}: {proportion:.2%}")
    
    print("\n有突变最终分布 (5%突变率)：")
    for strategy, proportion in result_with_mutation.final_distribution.items():
        print(f"  {strategy}: {proportion:.2%}")


def example_invasion_analysis():
    """示例：入侵分析"""
    print("\n" + "=" * 60)
    print("示例 3：入侵分析")
    print("=" * 60)
    
    analysis = InvasionAnalysis(population_size=100, generations=200)
    
    print("\n分析：TFT 能否入侵 AllD 种群？")
    result1 = analysis.analyze(AlwaysDefect, TitForTat, invader_fraction=0.1)
    print(f"  原住策略: {result1['resident_strategy']}")
    print(f"  入侵策略: {result1['invader_strategy']}")
    print(f"  初始入侵比例: {result1['initial_invader_fraction']:.2%}")
    print(f"  最终入侵比例: {result1['final_invader_fraction']:.2%}")
    print(f"  入侵成功: {'是' if result1['invasion_successful'] else '否'}")
    
    print("\n分析：AllD 能否入侵 TFT 种群？")
    result2 = analysis.analyze(TitForTat, AlwaysDefect, invader_fraction=0.1)
    print(f"  原住策略: {result2['resident_strategy']}")
    print(f"  入侵策略: {result2['invader_strategy']}")
    print(f"  初始入侵比例: {result2['initial_invader_fraction']:.2%}")
    print(f"  最终入侵比例: {result2['final_invader_fraction']:.2%}")
    print(f"  入侵成功: {'是' if result2['invasion_successful'] else '否'}")


def example_moran_process():
    """示例：Moran过程"""
    print("\n" + "=" * 60)
    print("示例 4：Moran过程")
    print("=" * 60)
    
    moran = MoranProcess(population_size=50, rounds_per_match=50)
    
    print("\nMoran过程模拟 (AllC vs AllD, 初始各25个)：")
    result = moran.run([AlwaysCooperate, AlwaysDefect], [25, 25])
    
    print(f"  是否固定: {'是' if result['fixation'] else '否'}")
    print(f"  最终策略: {result['final_strategy']}")
    print(f"  经历世代: {result['generations']}")


def example_visualization():
    """示例：演化可视化"""
    print("\n" + "=" * 60)
    print("示例 5：演化可视化")
    print("=" * 60)
    
    evolution = Evolution(
        population_size=100,
        generations=200,
        mutation_rate=0.01
    )
    
    strategy_classes = [AlwaysCooperate, AlwaysDefect, TitForTat]
    result = evolution.run(strategy_classes)
    
    strategy_distribution = {}
    strategy_names = ['始终合作', '始终背叛', '以牙还牙']
    
    for i, name in enumerate(strategy_names):
        strategy_distribution[name] = [
            h['distribution'].get(name, 0.0)
            for h in result.history
        ]
    
    try:
        plot_evolution(strategy_distribution, save_path="data/exports/evolution.png")
        print("\n策略分布演化图已保存至: data/exports/evolution.png")
    except Exception as e:
        print(f"\n可视化保存失败: {e}")


def main():
    """运行所有示例"""
    example_basic_evolution()
    example_evolution_with_mutation()
    example_invasion_analysis()
    example_moran_process()
    example_visualization()
    
    print("\n" + "=" * 60)
    print("Phase 4 示例运行完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
