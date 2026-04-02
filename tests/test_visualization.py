"""
测试可视化功能

该脚本用于验证收益矩阵可视化函数的实现。
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.payoff import PayoffMatrix
from viz.plots import plot_payoff_matrix, plot_combined_payoff_matrix

def test_visualization():
    print("=" * 60)
    print("测试可视化功能")
    print("=" * 60)
    
    print("\n创建收益矩阵...")
    matrix = PayoffMatrix()
    print(matrix)
    
    print("\n生成收益矩阵热力图...")
    fig1 = plot_payoff_matrix(matrix)
    print("[OK] 热力图生成成功")
    
    print("\n生成组合收益矩阵热力图...")
    fig2 = plot_combined_payoff_matrix(matrix)
    print("[OK] 组合热力图生成成功")
    
    print("\n测试保存功能...")
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
    os.makedirs(output_dir, exist_ok=True)
    
    save_path1 = os.path.join(output_dir, 'payoff_matrix.png')
    plot_payoff_matrix(matrix, save_path=save_path1)
    
    save_path2 = os.path.join(output_dir, 'combined_payoff_matrix.png')
    plot_combined_payoff_matrix(matrix, save_path=save_path2)
    
    print(f"\n图形已保存至: {output_dir}")
    
    print("\n" + "=" * 60)
    print("所有可视化测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    test_visualization()
