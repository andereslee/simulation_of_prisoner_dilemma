"""
测试收益矩阵模块

该脚本用于验证 PayoffMatrix 类和可视化函数的实现。
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.payoff import PayoffMatrix, COOPERATE, DEFECT

def test_payoff_matrix():
    print("=" * 60)
    print("测试 PayoffMatrix 类")
    print("=" * 60)
    
    print("\n1. 测试默认收益矩阵")
    matrix = PayoffMatrix()
    print(matrix)
    
    print("\n2. 测试 get_payoff 方法")
    print(f"双方合作 (C, C): {matrix.get_payoff('C', 'C')}")
    print(f"玩家1合作，玩家2背叛 (C, D): {matrix.get_payoff('C', 'D')}")
    print(f"玩家1背叛，玩家2合作 (D, C): {matrix.get_payoff('D', 'C')}")
    print(f"双方背叛 (D, D): {matrix.get_payoff('D', 'D')}")
    
    print("\n3. 测试 to_dataframe 方法")
    df = matrix.to_dataframe()
    print(df)
    
    print("\n4. 测试 validate 方法")
    try:
        matrix.validate()
        print("[OK] 默认矩阵验证通过")
    except ValueError as e:
        print(f"[ERROR] 验证失败: {e}")
    
    print("\n5. 测试自定义收益矩阵")
    custom_matrix = PayoffMatrix(T=6, R=4, P=2, S=0)
    print(custom_matrix)
    
    print("\n6. 测试无效收益矩阵（应该抛出异常）")
    try:
        invalid_matrix = PayoffMatrix(T=3, R=5, P=1, S=0)
        print("[ERROR] 应该抛出异常但没有")
    except ValueError as e:
        print(f"[OK] 正确抛出异常:\n{e}")
    
    print("\n7. 测试常量")
    print(f"COOPERATE = '{COOPERATE}'")
    print(f"DEFECT = '{DEFECT}'")
    
    print("\n" + "=" * 60)
    print("所有测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    test_payoff_matrix()
