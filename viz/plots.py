"""
可视化模块

该模块提供了囚徒困境模拟的可视化功能，包括：
- 收益矩阵热力图
- 策略演化图
- 性能指标图
"""

import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Optional
import os
import platform

# 配置中文字体
def _setup_chinese_font():
    """配置matplotlib中文字体"""
    system = platform.system()
    
    if system == 'Windows':
        font_names = ['Microsoft YaHei', 'SimHei', 'KaiTi', 'FangSong']
    elif system == 'Darwin':
        font_names = ['PingFang SC', 'Heiti SC', 'STHeiti']
    else:
        font_names = ['WenQuanYi Micro Hei', 'Noto Sans CJK SC', 'SimHei']
    
    font_found = False
    for font_name in font_names:
        try:
            plt.rcParams['font.sans-serif'] = [font_name]
            plt.rcParams['axes.unicode_minus'] = False
            font_found = True
            break
        except:
            continue
    
    if not font_found:
        plt.rcParams['axes.unicode_minus'] = False

_setup_chinese_font()


def plot_payoff_matrix(payoff_matrix, save_path: Optional[str] = None):
    """
    绘制收益矩阵的热力图
    
    该函数创建一个2x2的热力图，显示囚徒困境中不同策略组合下双方的收益。
    每个单元格显示 (玩家1收益, 玩家2收益) 的元组。
    
    Args:
        payoff_matrix (PayoffMatrix): 收益矩阵对象
        save_path (Optional[str]): 保存路径，如果为None则显示图形
    
    Returns:
        matplotlib.figure.Figure: 生成的图形对象
    
    Example:
        >>> from core.payoff import PayoffMatrix
        >>> matrix = PayoffMatrix()
        >>> plot_payoff_matrix(matrix, 'payoff_matrix.png')
    
    Note:
        需要安装 matplotlib 和 seaborn 库
    """
    actions = ['C', 'D']
    
    player1_payoffs = np.array([
        [payoff_matrix.get_payoff('C', 'C')[0], payoff_matrix.get_payoff('C', 'D')[0]],
        [payoff_matrix.get_payoff('D', 'C')[0], payoff_matrix.get_payoff('D', 'D')[0]]
    ])
    
    player2_payoffs = np.array([
        [payoff_matrix.get_payoff('C', 'C')[1], payoff_matrix.get_payoff('C', 'D')[1]],
        [payoff_matrix.get_payoff('D', 'C')[1], payoff_matrix.get_payoff('D', 'D')[1]]
    ])
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    sns.heatmap(
        player1_payoffs,
        annot=True,
        fmt='.1f',
        cmap='YlOrRd',
        xticklabels=actions,
        yticklabels=actions,
        cbar_kws={'label': '收益'},
        ax=ax1
    )
    ax1.set_title('玩家1收益矩阵', fontsize=14, fontweight='bold')
    ax1.set_xlabel('玩家2策略', fontsize=12)
    ax1.set_ylabel('玩家1策略', fontsize=12)
    
    sns.heatmap(
        player2_payoffs,
        annot=True,
        fmt='.1f',
        cmap='YlGnBu',
        xticklabels=actions,
        yticklabels=actions,
        cbar_kws={'label': '收益'},
        ax=ax2
    )
    ax2.set_title('玩家2收益矩阵', fontsize=14, fontweight='bold')
    ax2.set_xlabel('玩家2策略', fontsize=12)
    ax2.set_ylabel('玩家1策略', fontsize=12)
    
    fig.suptitle(
        f'囚徒困境收益矩阵\nT={payoff_matrix.T}, R={payoff_matrix.R}, P={payoff_matrix.P}, S={payoff_matrix.S}',
        fontsize=16,
        fontweight='bold',
        y=1.02
    )
    
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"收益矩阵热力图已保存至: {save_path}")
    
    return fig


def plot_combined_payoff_matrix(payoff_matrix, save_path: Optional[str] = None):
    """
    绘制组合收益矩阵热力图
    
    该函数创建一个单一的2x2热力图，在每个单元格中显示双方的组合收益。
    
    Args:
        payoff_matrix (PayoffMatrix): 收益矩阵对象
        save_path (Optional[str]): 保存路径，如果为None则显示图形
    
    Returns:
        matplotlib.figure.Figure: 生成的图形对象
    """
    actions = ['C', 'D']
    
    combined_payoffs = [
        ['(3, 3)', '(0, 5)'],
        ['(5, 0)', '(1, 1)']
    ]
    
    for i, a1 in enumerate(actions):
        for j, a2 in enumerate(actions):
            p1, p2 = payoff_matrix.get_payoff(a1, a2)
            combined_payoffs[i][j] = f'({p1}, {p2})'
    
    avg_payoffs = np.array([
        [payoff_matrix.get_payoff('C', 'C')[0], payoff_matrix.get_payoff('C', 'D')[0]],
        [payoff_matrix.get_payoff('D', 'C')[0], payoff_matrix.get_payoff('D', 'D')[0]]
    ])
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    sns.heatmap(
        avg_payoffs,
        annot=combined_payoffs,
        fmt='',
        cmap='coolwarm',
        xticklabels=actions,
        yticklabels=actions,
        cbar_kws={'label': '玩家1收益'},
        ax=ax
    )
    
    ax.set_title(
        f'囚徒困境收益矩阵\nT={payoff_matrix.T}, R={payoff_matrix.R}, P={payoff_matrix.P}, S={payoff_matrix.S}',
        fontsize=14,
        fontweight='bold'
    )
    ax.set_xlabel('玩家2策略', fontsize=12)
    ax.set_ylabel('玩家1策略', fontsize=12)
    
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"组合收益矩阵热力图已保存至: {save_path}")
    
    return fig


def plot_cumulative_payoff(history, strategy1_name="策略1", strategy2_name="策略2", save_path: Optional[str] = None):
    """
    绘制累计收益曲线
    
    Args:
        history (List[Dict]): 多轮博弈的历史记录
        strategy1_name (str): 策略1名称
        strategy2_name (str): 策略2名称
        save_path (Optional[str]): 保存路径
    
    Returns:
        matplotlib.figure.Figure: 生成的图形对象
    """
    rounds = [h['round'] for h in history]
    cumulative1 = [h['cumulative_payoff1'] for h in history]
    cumulative2 = [h['cumulative_payoff2'] for h in history]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.plot(rounds, cumulative1, 'b-', linewidth=2, label=strategy1_name, marker='o', markersize=3)
    ax.plot(rounds, cumulative2, 'r-', linewidth=2, label=strategy2_name, marker='s', markersize=3)
    
    ax.set_xlabel('轮次', fontsize=12)
    ax.set_ylabel('累计收益', fontsize=12)
    ax.set_title('累计收益曲线', fontsize=14, fontweight='bold')
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"累计收益曲线已保存至: {save_path}")
    
    return fig


def plot_action_timeline(history, strategy1_name="策略1", strategy2_name="策略2", save_path: Optional[str] = None):
    """
    绘制行为时间线
    
    Args:
        history (List[Dict]): 多轮博弈的历史记录
        strategy1_name (str): 策略1名称
        strategy2_name (str): 策略2名称
        save_path (Optional[str]): 保存路径
    
    Returns:
        matplotlib.figure.Figure: 生成的图形对象
    """
    rounds = [h['round'] for h in history]
    actions1 = [1 if h['action1'] == 'C' else 0 for h in history]
    actions2 = [1 if h['action2'] == 'C' else 0 for h in history]
    
    fig, ax = plt.subplots(figsize=(12, 4))
    
    ax.scatter(rounds, [1.5] * len(rounds), c=['green' if a == 1 else 'red' for a in actions1], 
               s=50, marker='o', label=strategy1_name)
    ax.scatter(rounds, [0.5] * len(rounds), c=['green' if a == 1 else 'red' for a in actions2], 
               s=50, marker='s', label=strategy2_name)
    
    ax.set_yticks([0.5, 1.5])
    ax.set_yticklabels([strategy2_name, strategy1_name])
    ax.set_xlabel('轮次', fontsize=12)
    ax.set_title('行为时间线 (绿色=合作, 红色=背叛)', fontsize=14, fontweight='bold')
    ax.set_xlim(0, len(rounds) + 1)
    ax.set_ylim(0, 2)
    ax.grid(True, alpha=0.3, axis='x')
    
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"行为时间线已保存至: {save_path}")
    
    return fig


def plot_tournament_results(results, save_path: Optional[str] = None):
    """
    绘制锦标赛结果柱状图
    
    Args:
        results (Dict[str, float]): 策略名称到总分的映射
        save_path (Optional[str]): 保存路径
    
    Returns:
        matplotlib.figure.Figure: 生成的图形对象
    """
    sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)
    strategies = [r[0] for r in sorted_results]
    scores = [r[1] for r in sorted_results]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(strategies)))
    bars = ax.bar(strategies, scores, color=colors)
    
    ax.set_xlabel('策略', fontsize=12)
    ax.set_ylabel('总分', fontsize=12)
    ax.set_title('锦标赛排行榜', fontsize=14, fontweight='bold')
    ax.set_xticklabels(strategies, rotation=45, ha='right')
    
    for bar, score in zip(bars, scores):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                f'{score:.1f}', ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"锦标赛排行榜已保存至: {save_path}")
    
    return fig


def plot_match_heatmap(match_matrix, strategy_names, save_path: Optional[str] = None):
    """
    绘制对阵热力图
    
    Args:
        match_matrix (np.ndarray): NxN矩阵，表示两两对阵得分
        strategy_names (List[str]): 策略名称列表
        save_path (Optional[str]): 保存路径
    
    Returns:
        matplotlib.figure.Figure: 生成的图形对象
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    
    sns.heatmap(
        match_matrix,
        annot=True,
        fmt='.1f',
        cmap='YlOrRd',
        xticklabels=strategy_names,
        yticklabels=strategy_names,
        cbar_kws={'label': '得分'},
        ax=ax
    )
    
    ax.set_title('锦标赛对阵热力图', fontsize=14, fontweight='bold')
    ax.set_xlabel('对手策略', fontsize=12)
    ax.set_ylabel('己方策略', fontsize=12)
    
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"对阵热力图已保存至: {save_path}")
    
    return fig


def plot_evolution(strategy_distribution, save_path: Optional[str] = None):
    """
    绘制策略分布演化图
    
    Args:
        strategy_distribution (Dict[str, List[float]]): 策略名称到比例列表的映射
        save_path (Optional[str]): 保存路径
    
    Returns:
        matplotlib.figure.Figure: 生成的图形对象
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    generations = range(len(next(iter(strategy_distribution.values()))))
    
    ax.stackplot(
        generations,
        *strategy_distribution.values(),
        labels=strategy_distribution.keys(),
        alpha=0.8
    )
    
    ax.set_xlabel('世代', fontsize=12)
    ax.set_ylabel('策略比例', fontsize=12)
    ax.set_title('策略分布演化', fontsize=14, fontweight='bold')
    ax.legend(loc='upper right')
    ax.set_ylim(0, 1)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"策略分布演化图已保存至: {save_path}")
    
    return fig


def plot_spatial_distribution(grid, save_path: Optional[str] = None):
    """
    绘制空间分布热力图
    
    Args:
        grid (np.ndarray): LxL网格，表示策略分布
        save_path (Optional[str]): 保存路径
    
    Returns:
        matplotlib.figure.Figure: 生成的图形对象
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    
    cmap = plt.cm.RdYlGn
    im = ax.imshow(grid, cmap=cmap, interpolation='nearest')
    
    ax.set_title('空间策略分布 (绿色=合作, 红色=背叛)', fontsize=14, fontweight='bold')
    ax.set_xlabel('X', fontsize=12)
    ax.set_ylabel('Y', fontsize=12)
    
    cbar = plt.colorbar(im, ax=ax, ticks=[0, 1])
    cbar.set_ticklabels(['背叛', '合作'])
    
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"空间分布热力图已保存至: {save_path}")
    
    return fig
