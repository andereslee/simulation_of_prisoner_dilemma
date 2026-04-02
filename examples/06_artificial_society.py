"""
Phase 6 示例：人工社会仿真

该示例展示人工社会仿真的功能：
1. 资源景观
2. Agent移动和博弈
3. 繁殖和学习机制
4. 综合仪表盘
"""

import sys
sys.path.insert(0, '.')

from core.society import ArtificialSociety
from strategies.basic import AlwaysCooperate, AlwaysDefect
from strategies.reciprocal import TitForTat
import numpy as np


def example_basic_society():
    """示例：基础人工社会"""
    print("=" * 60)
    print("示例 1：基础人工社会仿真")
    print("=" * 60)
    
    society = ArtificialSociety(
        grid_size=50,
        initial_population=200
    )
    
    result = society.run(steps=200)
    
    print(f"\n仿真完成！")
    print(f"  模拟步数: {result.steps}")
    print(f"  初始人口: {result.population_history[0]}")
    print(f"  最终人口: {result.population_history[-1]}")
    print(f"  最终平均财富: {result.wealth_history[-1]:.2f}")
    print(f"  最终合作率: {result.cooperation_history[-1]:.2%}")
    print(f"  最终基尼系数: {result.gini_history[-1]:.3f}")


def example_population_dynamics():
    """示例：人口动态"""
    print("\n" + "=" * 60)
    print("示例 2：人口动态分析")
    print("=" * 60)
    
    society = ArtificialSociety(
        grid_size=40,
        initial_population=300
    )
    
    result = society.run(steps=300)
    
    pop_history = result.population_history
    max_pop = max(pop_history)
    min_pop = min(pop_history)
    max_idx = pop_history.index(max_pop)
    min_idx = pop_history.index(min_pop)
    
    print(f"\n人口统计：")
    print(f"  最大人口: {max_pop} (步数 {max_idx})")
    print(f"  最小人口: {min_pop} (步数 {min_idx})")
    print(f"  平均人口: {np.mean(pop_history):.0f}")


def example_wealth_distribution():
    """示例：财富分布"""
    print("\n" + "=" * 60)
    print("示例 3：财富分布分析")
    print("=" * 60)
    
    society = ArtificialSociety(
        grid_size=40,
        initial_population=200
    )
    
    result = society.run(steps=200)
    
    wealth_history = result.wealth_history
    gini_history = result.gini_history
    
    print(f"\n财富统计：")
    print(f"  最高平均财富: {max(wealth_history):.2f}")
    print(f"  最低平均财富: {min(wealth_history):.2f}")
    print(f"  最高基尼系数: {max(gini_history):.3f}")
    print(f"  最低基尼系数: {min(gini_history):.3f}")
    print(f"  最终基尼系数: {gini_history[-1]:.3f}")


def example_strategy_evolution():
    """示例：策略演化"""
    print("\n" + "=" * 60)
    print("示例 4：策略演化分析")
    print("=" * 60)
    
    strategy_configs = [
        ([AlwaysCooperate, AlwaysDefect], "AllC vs AllD"),
        ([AlwaysCooperate, AlwaysDefect, TitForTat], "AllC, AllD, TFT"),
    ]
    
    for strategy_classes, name in strategy_configs:
        society = ArtificialSociety(
            grid_size=40,
            initial_population=200
        )
        
        result = society.run(steps=200, strategy_classes=strategy_classes)
        
        print(f"\n{name}：")
        print(f"  最终人口: {result.population_history[-1]}")
        print(f"  最终合作率: {result.cooperation_history[-1]:.2%}")


def example_learning_effect():
    """示例：学习效应"""
    print("\n" + "=" * 60)
    print("示例 5：学习效应分析")
    print("=" * 60)
    
    society_no_learning = ArtificialSociety(
        grid_size=40,
        initial_population=200,
        learning_prob=0.0
    )
    
    society_with_learning = ArtificialSociety(
        grid_size=40,
        initial_population=200,
        learning_prob=0.2
    )
    
    strategy_classes = [AlwaysCooperate, AlwaysDefect, TitForTat]
    
    result_no_learning = society_no_learning.run(steps=200, strategy_classes=strategy_classes)
    result_with_learning = society_with_learning.run(steps=200, strategy_classes=strategy_classes)
    
    print("\n无学习机制：")
    print(f"  最终合作率: {result_no_learning.cooperation_history[-1]:.2%}")
    
    print("\n有学习机制 (20%概率)：")
    print(f"  最终合作率: {result_with_learning.cooperation_history[-1]:.2%}")


def example_dashboard():
    """示例：综合仪表盘"""
    print("\n" + "=" * 60)
    print("示例 6：综合仪表盘")
    print("=" * 60)
    
    society = ArtificialSociety(
        grid_size=50,
        initial_population=300
    )
    
    result = society.run(steps=300)
    
    print("\n=== 仿真摘要 ===")
    print(f"模拟步数: {result.steps}")
    
    print("\n--- 人口 ---")
    print(f"初始: {result.population_history[0]}")
    print(f"最终: {result.population_history[-1]}")
    print(f"变化: {result.population_history[-1] - result.population_history[0]:+d}")
    
    print("\n--- 财富 ---")
    print(f"初始平均: {result.wealth_history[0]:.2f}")
    print(f"最终平均: {result.wealth_history[-1]:.2f}")
    
    print("\n--- 合作 ---")
    print(f"初始合作率: {result.cooperation_history[0]:.2%}")
    print(f"最终合作率: {result.cooperation_history[-1]:.2%}")
    
    print("\n--- 不平等 ---")
    print(f"初始基尼系数: {result.gini_history[0]:.3f}")
    print(f"最终基尼系数: {result.gini_history[-1]:.3f}")


def main():
    """运行所有示例"""
    example_basic_society()
    example_population_dynamics()
    example_wealth_distribution()
    example_strategy_evolution()
    example_learning_effect()
    example_dashboard()
    
    print("\n" + "=" * 60)
    print("Phase 6 示例运行完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
