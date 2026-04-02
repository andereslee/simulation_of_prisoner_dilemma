

# 囚徒困境计算机模拟系统 — 产品需求文档 (PRD)

> **版本**：v1.0  
> **日期**：2026-04-02  
> **作者**：[待填写]  
> **状态**：初稿

---

## 一、项目概述

### 1.1 项目背景

囚徒困境（Prisoner's Dilemma）是博弈论中最经典的模型之一，自 1950 年 Flood 与 Dresher 提出、Tucker 命名以来，经过 Axelrod 的策略竞赛（1980–1984）、演化博弈论（Maynard Smith, 1982）、空间博弈（Nowak & May, 1992）以及基于主体的社会仿真（Epstein & Axtell, 1996）等多个阶段的发展，已成为研究合作涌现的核心框架。

本项目旨在构建一个**渐进式、可扩展**的囚徒困境计算机模拟系统，从最简单的单轮两人博弈出发，逐步推进至多轮重复博弈、多策略竞赛、演化动态、空间/网络博弈，直至完整的人工社会仿真，为学习者和研究者提供一个完整的实验平台。

### 1.2 项目目标

| 编号 | 目标 | 说明 |
|:---:|------|------|
| G1 | **教学可用** | 每个模块可独立运行、独立演示，适合教学和自学 |
| G2 | **理论对齐** | 每个阶段严格对应经典文献的核心模型 |
| G3 | **渐进复杂** | 从单轮 → 多轮 → 多策略 → 演化 → 空间 → 人工社会，逐层推进 |
| G4 | **可视化** | 每个模块配备直观的数据可视化输出 |
| G5 | **可扩展** | 用户可自定义策略、参数、网络拓扑 |

### 1.3 理论文献对应关系

| 阶段 | 对应核心文献 |
|------|-------------|
| Phase 1：单轮博弈 | Flood (1952); Rapoport & Chammah (1965) |
| Phase 2：有限次重复博弈 | Kreps, Milgrom, Roberts & Wilson (1982) |
| Phase 3：无限次重复博弈与策略竞赛 | Axelrod (1980, 1984); Fudenberg & Maskin (1986) |
| Phase 4：演化博弈 | Axelrod & Hamilton (1981); Maynard Smith (1982); Nowak & Sigmund (1993) |
| Phase 5：空间 / 网络博弈 | Nowak & May (1992); Nowak (2006) |
| Phase 6：人工社会仿真 | Epstein & Axtell (1996) |

### 1.4 术语定义

| 术语 | 定义 |
|------|------|
| **合作（Cooperate, C）** | 玩家选择对双方更有利的协作行为 |
| **背叛（Defect, D）** | 玩家选择对自己短期最优但损害对方的行为 |
| **收益矩阵（Payoff Matrix）** | 定义不同行为组合下各玩家获得的收益 |
| **策略（Strategy）** | 玩家在博弈中决定行为的规则/算法 |
| **轮次（Round）** | 一次完整的博弈交互 |
| **世代（Generation）** | 演化博弈中的一个淘汰/繁殖周期 |
| **Agent** | 仿真中的独立决策个体 |
| **ABM** | Agent-Based Model，基于主体的建模方法 |

---

## 二、用户与使用场景

### 2.1 目标用户

| 用户类型 | 需求特征 |
|----------|---------|
| **学生/自学者** | 通过交互式模拟理解囚徒困境核心概念 |
| **研究人员** | 自定义参数与策略，跑实验、导出数据 |
| **教师** | 课堂演示，逐步展示从简单到复杂的模型 |

### 2.2 核心使用场景

| 场景 | 描述 |
|------|------|
| UC-1 | 学生运行单轮博弈，理解收益矩阵与纳什均衡 |
| UC-2 | 学生调整重复博弈轮次，观察合作出现条件 |
| UC-3 | 研究者复现 Axelrod 锦标赛，比较多种策略 |
| UC-4 | 研究者设置演化参数，观察策略在种群中的演化轨迹 |
| UC-5 | 研究者构建网络拓扑，研究空间结构对合作的影响 |
| UC-6 | 研究者搭建含资源、移动、学习的人工社会 |
| UC-7 | 用户自定义新策略并注入任意阶段进行测试 |

---

## 三、系统架构

### 3.1 整体架构

```
┌──────────────────────────────────────────────────────────┐
│                    可视化与交互层 (UI)                      │
│   图表渲染 ｜ 参数面板 ｜ 动画回放 ｜ 数据导出              │
├──────────────────────────────────────────────────────────┤
│                    仿真引擎层 (Core)                       │
│   博弈引擎 ｜ 策略管理器 ｜ 演化引擎 ｜ 空间/网络引擎       │
├──────────────────────────────────────────────────────────┤
│                    策略层 (Strategies)                     │
│   内置策略库 ｜ 自定义策略接口 ｜ 策略注册器                 │
├──────────────────────────────────────────────────────────┤
│                    数据层 (Data)                           │
│   博弈记录 ｜ 统计聚合 ｜ 数据导出 (CSV / JSON)            │
└──────────────────────────────────────────────────────────┘
```

### 3.2 技术选型建议

| 组件 | 建议技术 | 理由 |
|------|---------|------|
| 核心语言 | **Python 3.10+** | 科研生态成熟，策略编写门槛低 |
| 仿真框架 | **Mesa**（ABM 框架） | Phase 5–6 需要，且与 Epstein & Axtell 传统一脉相承 |
| 可视化 | **Matplotlib** + **Plotly** | 静态图 + 交互图 |
| 空间/网络 | **NetworkX** | 网络拓扑构建与分析 |
| Web 前端（可选） | **Streamlit** 或 **Panel** | 快速搭建交互式参数面板 |
| 数据存储 | **Pandas DataFrame** → CSV/JSON | 轻量、通用 |

### 3.3 核心模块划分

| 模块 | 职责 |
|------|------|
| `payoff.py` | 收益矩阵定义与管理 |
| `strategy.py` | 策略基类 + 内置策略库 |
| `game.py` | 单轮 / 多轮博弈引擎 |
| `tournament.py` | 多策略循环锦标赛 |
| `evolution.py` | 演化动态引擎 |
| `spatial.py` | 空间网格 / 网络博弈引擎 |
| `society.py` | 人工社会仿真引擎 |
| `viz.py` | 可视化工具集 |
| `export.py` | 数据导出 |
| `config.py` | 全局参数配置 |

---

## 四、功能需求（按 Phase 分层）

### Phase 1：单轮两人博弈

> **对应文献**：Flood (1952); Rapoport & Chammah (1965)

#### 目标
实现最基础的囚徒困境模型，理解收益矩阵与纳什均衡。

#### 功能清单

| 编号 | 功能 | 优先级 | 说明 |
|:---:|------|:---:|------|
| F1.1 | 默认收益矩阵 | P0 | 预设经典矩阵：T=5, R=3, P=1, S=0（T > R > P > S, 2R > T+S） |
| F1.2 | 自定义收益矩阵 | P1 | 用户可修改 T, R, P, S 四个值，系统自动校验约束 |
| F1.3 | 双人单轮博弈 | P0 | 两个策略各选一次行为，返回各自收益 |
| F1.4 | 收益矩阵可视化 | P0 | 以表格 / 热力图形式展示 |
| F1.5 | 纳什均衡标注 | P1 | 自动标出纳什均衡位置 |
| F1.6 | 人机交互模式 | P2 | 用户作为玩家之一，手动选择 C 或 D |

#### 收益矩阵默认值

|  | 对方合作 (C) | 对方背叛 (D) |
|---|:---:|:---:|
| **我合作 (C)** | R=3, R=3 | S=0, T=5 |
| **我背叛 (D)** | T=5, S=0 | P=1, P=1 |

> 约束条件：T > R > P > S 且 2R > T + S

---

### Phase 2：有限次重复博弈

> **对应文献**：Kreps, Milgrom, Roberts & Wilson (1982)

#### 目标
展示在已知轮次的重复博弈中，合作为什么仍然可能出现（不完全信息下的声誉效应）。

#### 功能清单

| 编号 | 功能 | 优先级 | 说明 |
|:---:|------|:---:|------|
| F2.1 | 固定轮次博弈 | P0 | 设定 N 轮（如 10、50、100、200），两个策略对弈 |
| F2.2 | 历史记录 | P0 | 每轮记录双方行为与累计收益 |
| F2.3 | 逐轮回放 | P1 | 可视化逐轮行为序列（时间线图） |
| F2.4 | 累计收益曲线 | P0 | 折线图展示双方收益随轮次的变化 |
| F2.5 | 合作率统计 | P0 | 统计每个策略的合作频率 |
| F2.6 | 末端效应观察 | P1 | 高亮显示最后若干轮行为变化（用于观察"最后一轮必背叛"的逆向归纳） |

#### 内置策略（Phase 2 最低要求）

| 策略名 | 规则 |
|--------|------|
| **Always Cooperate** | 始终合作 |
| **Always Defect** | 始终背叛 |
| **Tit for Tat** | 首轮合作，之后复制对方上一轮行为 |
| **Random** | 每轮以 50% 概率随机选择 |
| **Grudger（铁公鸡）** | 首轮合作，一旦对方背叛则永远背叛 |

---

### Phase 3：无限次重复博弈与策略锦标赛

> **对应文献**：Axelrod (1980, 1984); Fudenberg & Maskin (1986)

#### 目标
复现 Axelrod 锦标赛范式，系统性比较多种策略的表现。

#### 功能清单

| 编号 | 功能 | 优先级 | 说明 |
|:---:|------|:---:|------|
| F3.1 | 概率终止机制 | P0 | 每轮以概率 $w$ 继续（模拟无限博弈），替代固定轮次 |
| F3.2 | 折扣因子 | P1 | 支持折扣因子 $\delta$，未来收益按 $\delta^t$ 折算 |
| F3.3 | 循环锦标赛 | P0 | 所有策略两两对阵，统计总收益排名 |
| F3.4 | 多次锦标赛统计 | P1 | 重复运行 K 次锦标赛取平均，消除随机波动 |
| F3.5 | 锦标赛排行榜 | P0 | 表格 + 柱状图展示各策略总分 |
| F3.6 | 对阵热力图 | P0 | N×N 热力图展示两两对阵的得分 |
| F3.7 | 噪声机制 | P1 | 以概率 $\epsilon$ 将玩家的实际行为翻转（模拟误解/失误） |
| F3.8 | 自定义策略注入 | P0 | 用户编写 Python 策略类，注册后参加锦标赛 |

#### 扩展策略库（Phase 3 新增）

| 策略名 | 规则 | 来源 |
|--------|------|------|
| **Generous Tit for Tat** | 对方背叛时，以概率 $p$ 仍然合作 | Nowak & Sigmund (1992) |
| **Suspicious Tit for Tat** | 首轮背叛，之后复制对方上一轮行为 | Axelrod 竞赛变体 |
| **Tit for Two Tats** | 对方连续背叛两次才报复 | Axelrod (1984) |
| **Pavlov / Win-Stay Lose-Shift** | 上轮结果好则保持，不好则切换 | Nowak & Sigmund (1993) |
| **Joss** | 类似 TFT，但以 10% 概率偷偷背叛 | Axelrod 竞赛参赛策略 |
| **Adaptive** | 前若干轮试探，之后根据对方合作率调整 | 通用 |

#### 自定义策略接口规范

```python
from abc import ABC, abstractmethod

class Strategy(ABC):
    """策略基类，所有自定义策略必须继承此类。"""

    name: str = "Unnamed Strategy"

    def __init__(self):
        self.history_self = []    # 自己的历史行为
        self.history_opponent = [] # 对手的历史行为

    @abstractmethod
    def choose(self) -> str:
        """
        返回 'C'（合作）或 'D'（背叛）。
        可通过 self.history_self 和 self.history_opponent 获取历史信息。
        """
        pass

    def update(self, my_action: str, opponent_action: str):
        """每轮结束后由引擎调用，更新历史记录。"""
        self.history_self.append(my_action)
        self.history_opponent.append(opponent_action)

    def reset(self):
        """新对局开始前重置状态。"""
        self.history_self = []
        self.history_opponent = []
```

---

### Phase 4：演化博弈

> **对应文献**：Axelrod & Hamilton (1981); Maynard Smith (1982); Nowak & Sigmund (1993)

#### 目标
在种群层面观察策略的演化动态——哪些策略在自然选择中存活、扩散或灭亡。

#### 功能清单

| 编号 | 功能 | 优先级 | 说明 |
|:---:|------|:---:|------|
| F4.1 | 种群初始化 | P0 | 设定种群大小 N，按比例分配各策略 |
| F4.2 | 适应度计算 | P0 | 每一世代，个体与其他个体对弈，累计收益 = 适应度 |
| F4.3 | 复制动态（Replicator Dynamics） | P0 | 适应度高的策略在下一代中占比增大 |
| F4.4 | 策略分布演化图 | P0 | 面积图 / 堆叠折线图展示各策略比例随世代变化 |
| F4.5 | 突变机制 | P1 | 每一世代以概率 $\mu$ 随机将个体策略替换为其他策略 |
| F4.6 | 入侵分析 | P1 | 在一个全 X 策略种群中注入少量 Y 策略，观察 Y 能否入侵 |
| F4.7 | 演化稳定策略（ESS）检测 | P2 | 自动判断当前种群是否达到演化稳定状态 |
| F4.8 | Moran 过程 | P2 | 支持有限种群的随机演化模型（Moran Process） |

#### 关键参数

| 参数 | 符号 | 默认值 | 说明 |
|------|:---:|:---:|------|
| 种群大小 | $N$ | 100 | Agent 总数 |
| 世代数 | $G$ | 500 | 模拟运行总世代数 |
| 每世代对弈轮次 | $R$ | 50 | 每对个体对弈的轮数 |
| 突变率 | $\mu$ | 0.01 | 每世代每个个体突变的概率 |
| 噪声率 | $\epsilon$ | 0.05 | 行为翻转概率 |

---

### Phase 5：空间 / 网络博弈

> **对应文献**：Nowak & May (1992); Nowak (2006)

#### 目标
引入空间结构和网络拓扑，研究"和谁博弈"如何影响合作的涌现与维持。

#### 功能清单

| 编号 | 功能 | 优先级 | 说明 |
|:---:|------|:---:|------|
| F5.1 | 二维网格空间 | P0 | $L \times L$ 网格，每个格点一个 Agent，与邻居对弈 |
| F5.2 | 邻域定义 | P0 | 支持 Von Neumann（4邻域）和 Moore（8邻域）|
| F5.3 | 网络拓扑支持 | P1 | 支持：规则网格、随机网络（Erdős–Rényi）、小世界网络（Watts-Strogatz）、无标度网络（Barabási-Albert） |
| F5.4 | 空间策略更新规则 | P0 | 每一世代，个体模仿邻居中收益最高者的策略 |
| F5.5 | 空间分布热力图 | P0 | 彩色网格图展示策略的空间分布 |
| F5.6 | 动画播放 | P1 | 逐世代播放空间分布变化动画 |
| F5.7 | 合作团簇检测 | P2 | 识别并统计合作者形成的空间团簇 |
| F5.8 | 网络指标统计 | P2 | 度分布、聚类系数、合作率与网络位置的关系 |

#### 关键参数

| 参数 | 默认值 | 说明 |
|------|:---:|------|
| 网格尺寸 $L$ | 50 | $50 \times 50 = 2500$ 个 Agent |
| 邻域类型 | Moore | 8 个邻居 |
| 边界条件 | 周期性 | 上下左右环绕 |
| 初始合作者比例 | 0.5 | 随机分布 |
| 更新方式 | 同步更新 | 所有个体同时更新（也可选异步） |

---

### Phase 6：人工社会仿真

> **对应文献**：Epstein & Axtell (1996) _Growing Artificial Societies_

#### 目标
构建一个包含资源、移动、学习、视野等多维度的人工社会，在更丰富的环境中观察合作的涌现。

#### 功能清单

| 编号 | 功能 | 优先级 | 说明 |
|:---:|------|:---:|------|
| F6.1 | 资源景观 | P0 | 二维空间中分布可再生资源（类似 Sugarscape） |
| F6.2 | Agent 属性 | P0 | 每个 Agent 拥有：位置、策略、财富、视野、代谢率 |
| F6.3 | 移动规则 | P0 | Agent 向视野内资源最多的空格移动 |
| F6.4 | 博弈交互 | P0 | Agent 与相邻 Agent 进行囚徒困境博弈 |
| F6.5 | 财富积累 | P0 | 资源采集 + 博弈收益 → 财富；财富 ≤ 0 则死亡 |
| F6.6 | 繁殖机制 | P1 | 财富超过阈值可繁殖，后代继承策略（可变异） |
| F6.7 | 学习 / 模仿 | P1 | Agent 以一定概率模仿邻近高收益者的策略 |
| F6.8 | 贸易机制 | P2 | Agent 之间可进行资源交换 |
| F6.9 | 制度 / 惩罚规则 | P2 | 引入第三方惩罚机制（如惩罚背叛者的成本与效果） |
| F6.10 | 综合仪表盘 | P0 | 实时显示：种群数量、平均财富、策略分布、合作率、基尼系数 |

#### Agent 属性模型

| 属性 | 类型 | 说明 |
|------|------|------|
| `position` | (x, y) | 空间位置 |
| `strategy` | Strategy | 博弈策略 |
| `wealth` | float | 当前财富值 |
| `vision` | int | 视野范围（1–6格） |
| `metabolism` | float | 每轮消耗资源量 |
| `age` | int | 当前年龄 |
| `max_age` | int | 最大寿命 |

---

## 五、非功能需求

### 5.1 性能需求

| 指标 | 要求 |
|------|------|
| Phase 1–3 单次运行 | < 5 秒（万轮级） |
| Phase 4 演化模拟 | 500 世代 × 100 Agent < 30 秒 |
| Phase 5 空间博弈 | 50×50 网格 × 200 世代 < 60 秒 |
| Phase 6 人工社会 | 50×50 空间 × 1000 Agent × 500 步 < 5 分钟 |

### 5.2 可扩展性

- **策略可插拔**：任何阶段都可通过继承 `Strategy` 基类添加新策略
- **参数可配置**：所有关键参数通过配置文件或 UI 面板调整
- **引擎可组合**：Phase 4–6 的引擎可以组合使用（如在网络结构上跑演化动态）

### 5.3 数据输出

| 格式 | 内容 |
|------|------|
| **CSV** | 每轮行为记录、每世代策略分布、Agent 状态快照 |
| **JSON** | 完整实验配置 + 结果 |
| **PNG / SVG** | 图表输出 |
| **GIF / MP4**（可选） | 空间博弈动画 |

### 5.4 代码质量

- 模块间低耦合，每个 Phase 可独立运行
- 关键函数附单元测试
- 策略类附 docstring 说明对应的理论背景
- 提供 `examples/` 目录，含各 Phase 的示例脚本

---

## 六、项目结构

```
prisoners-dilemma-sim/
│
├── README.md
├── requirements.txt
├── config.yaml                  # 全局默认参数
│
├── core/
│   ├── __init__.py
│   ├── payoff.py                # 收益矩阵
│   ├── strategy.py              # 策略基类 + 内置策略
│   ├── game.py                  # 单轮 / 多轮博弈引擎
│   ├── tournament.py            # 锦标赛引擎
│   ├── evolution.py             # 演化动态引擎
│   ├── spatial.py               # 空间 / 网络博弈引擎
│   └── society.py               # 人工社会仿真引擎
│
├── strategies/
│   ├── __init__.py
│   ├── basic.py                 # AlwaysCooperate, AlwaysDefect, Random
│   ├── reciprocal.py            # TitForTat, GTFT, TFT2T, Pavlov
│   ├── exploitative.py          # Joss, SuspiciousTFT, Grudger
│   └── custom/                  # 用户自定义策略目录
│       └── example_strategy.py
│
├── viz/
│   ├── __init__.py
│   ├── plots.py                 # 静态图表
│   ├── animation.py             # 动画生成
│   └── dashboard.py             # 交互式仪表盘（Streamlit）
│
├── data/
│   └── exports/                 # 实验数据输出目录
│
├── tests/
│   ├── test_payoff.py
│   ├── test_strategies.py
│   ├── test_game.py
│   ├── test_tournament.py
│   ├── test_evolution.py
│   └── test_spatial.py
│
├── examples/
│   ├── 01_single_round.py
│   ├── 02_repeated_game.py
│   ├── 03_tournament.py
│   ├── 04_evolution.py
│   ├── 05_spatial_game.py
│   └── 06_artificial_society.py
│
└── docs/
    ├── theory_notes.md          # 各阶段理论说明与文献引用
    └── user_guide.md            # 使用指南
```

---

## 七、开发路线图

```
Phase 1 ─── Phase 2 ─── Phase 3 ─── Phase 4 ─── Phase 5 ─── Phase 6
 单轮博弈    有限重复     锦标赛       演化博弈     空间博弈    人工社会
 (1 周)     (1 周)      (2 周)       (2 周)      (2 周)     (3 周)
                                                            
  ├─ 收益矩阵  ├─ 多轮引擎  ├─ 循环赛     ├─ 复制动态   ├─ 网格空间  ├─ 资源景观
  ├─ 基础策略  ├─ 历史记录  ├─ 噪声机制   ├─ 突变机制   ├─ 网络拓扑  ├─ 移动/繁殖
  └─ 基础可视化 └─ 逐轮回放  ├─ 扩展策略库  ├─ 入侵分析   ├─ 热力图    ├─ 学习/模仿
                           └─ 自定义接口  └─ 演化图     └─ 动画      └─ 仪表盘
```

| 阶段 | 预估工期 | 交付物 |
|------|:---:|------|
| Phase 1 | 1 周 | 可运行的单轮博弈 + 收益矩阵可视化 |
| Phase 2 | 1 周 | 多轮博弈引擎 + 5 个基础策略 + 逐轮可视化 |
| Phase 3 | 2 周 | 锦标赛系统 + 10+ 策略 + 自定义接口 + 排行榜/热力图 |
| Phase 4 | 2 周 | 演化引擎 + 策略分布动态图 + 入侵分析 |
| Phase 5 | 2 周 | 空间/网络引擎 + 4 种拓扑 + 空间动画 |
| Phase 6 | 3 周 | 人工社会完整仿真 + 综合仪表盘 |
| **总计** | **约 11 周** | |

---

## 八、验收标准

### Phase 1 验收
- [ ] 可运行单轮博弈，输出正确收益
- [ ] 收益矩阵约束校验通过
- [ ] 热力图 / 表格正确显示

### Phase 2 验收
- [ ] 5 个内置策略行为正确
- [ ] 100 轮对弈记录完整
- [ ] 合作率统计与手动计算一致

### Phase 3 验收
- [ ] 循环锦标赛中所有策略两两对阵
- [ ] 在经典参数下 Tit for Tat 表现优异（复现 Axelrod 结论）
- [ ] 噪声 $\epsilon = 0.05$ 下 Generous TFT 优于 TFT（复现 Nowak & Sigmund 结论）
- [ ] 自定义策略可成功注入并参赛

### Phase 4 验收
- [ ] 全 Defect 种群中少量 TFT 无法入侵（验证理论预测）
- [ ] 加入群体选择/空间结构后 TFT 可入侵（对比验证）
- [ ] 演化曲线平滑，无明显 bug

### Phase 5 验收
- [ ] 复现 Nowak & May (1992) 的空间混沌图案
- [ ] 不同网络拓扑下合作率有显著差异
- [ ] 动画可正常播放

### Phase 6 验收
- [ ] Agent 可在资源景观上移动、采集、博弈
- [ ] 种群数量和策略分布动态变化
- [ ] 仪表盘实时更新关键指标

---

## 九、风险与应对

| 风险 | 概率 | 影响 | 应对策略 |
|------|:---:|:---:|------|
| Phase 6 复杂度超预期 | 高 | 高 | 先实现最小可行版（无贸易/制度），后续迭代 |
| 大规模仿真性能不足 | 中 | 中 | 引入 NumPy 向量化 / 局部并行；降低默认参数 |
| 可视化动画卡顿 | 中 | 低 | 采用帧缓存 + 降采样 |
| 策略自定义安全风险 | 低 | 中 | 对用户代码做沙箱隔离或限制 import |

---

## 十、参考文献

1. Flood, M. M. (1952). *Some Experimental Games*. RAND Research Memorandum.
2. Rapoport, A., & Chammah, A. M. (1965). *Prisoner's Dilemma: A Study in Conflict and Cooperation*. University of Michigan Press.
3. Axelrod, R. (1980). Effective Choice in the Prisoner's Dilemma. *Journal of Conflict Resolution*, 24(1), 3–25.
4. Axelrod, R., & Hamilton, W. D. (1981). The Evolution of Cooperation. *Science*, 211(4489), 1390–1396.
5. Kreps, D. M., Milgrom, P., Roberts, J., & Wilson, R. (1982). Rational Cooperation in the Finitely Repeated Prisoners' Dilemma. *Journal of Economic Theory*, 27(2), 245–252.
6. Maynard Smith, J. (1982). *Evolution and the Theory of Games*. Cambridge University Press.
7. Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.
8. Fudenberg, D., & Maskin, E. (1986). The Folk Theorem in Repeated Games with Discounting or with Incomplete Information. *Econometrica*, 54(3), 533–554.
9. Nowak, M. A., & May, R. M. (1992). Evolutionary Games and Spatial Chaos. *Nature*, 359, 826–829.
10. Nowak, M. A., & Sigmund, K. (1993). A Strategy of Win-Stay, Lose-Shift That Outperforms Tit-for-Tat. *Nature*, 364, 56–58.
11. Epstein, J. M., & Axtell, R. (1996). *Growing Artificial Societies: Social Science from the Bottom Up*. MIT Press.
12. Nowak, M. A. (2006). Five Rules for the Evolution of Cooperation. *Science*, 314(5805), 1560–1563.

