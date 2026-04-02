# 囚徒困境模拟系统

## 项目简介

本项目是一个用于模拟囚徒困境博弈的系统，支持多种策略的演化、空间博弈和人工社会建模。

## 安装说明

```bash
pip install -r requirements.txt
```

## 快速开始

```python
from core.simulation import Simulation

sim = Simulation(config_path='config.yaml')
sim.run()
```

## 项目结构

```
simulation_in_social_science/
├── core/               # 核心模拟引擎
├── strategies/         # 博弈策略实现
│   └── custom/         # 自定义策略
├── viz/                # 可视化模块
├── tests/              # 测试文件
├── data/               # 数据存储
│   └── exports/        # 导出数据
├── docs/               # 文档
├── config.yaml         # 全局配置
└── requirements.txt    # 依赖文件
```
