# 囚徒困境模拟系统

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)

## 🎮 在线体验

**👉 [点击这里在线体验囚徒困境模拟](https://simulation-of-prisoner-dilemma.onrender.com)**

无需安装，直接在浏览器中运行各种博弈模拟实验！

## 📖 项目简介

本项目是一个完整的囚徒困境博弈模拟系统，包含：

- **6大核心模块**：单次博弈、重复博弈、锦标赛、演化博弈、空间博弈、人工社会
- **Web可视化界面**：基于Flask + Plotly的交互式图表
- **多种经典策略**：合作、背叛、以牙还牙、宽容以牙还牙等
- **实时数据分析**：人口变化、合作率、财富分布、基尼系数等

## 🚀 快速开始

### 本地安装

```bash
# 克隆仓库
git clone https://github.com/andereslee/simulation_of_prisoner_dilemma.git
cd simulation_of_prisoner_dilemma

# 安装依赖
pip install -r requirements.txt

# 启动Web服务
cd web
python app.py
```

然后访问 `http://localhost:5000` 即可使用。

### 命令行使用

```python
from core.simulation import Simulation

sim = Simulation(config_path='config.yaml')
sim.run()
```

## 🎯 功能模块

### 1. 单次博弈 (Single Game)
模拟两个参与者之间的一次性囚徒困境博弈。

- 支持自定义收益矩阵
- 可视化收益曲线
- 策略对比分析

### 2. 重复博弈 (Repeated Game)
模拟同一对参与者进行多轮重复博弈。

- 支持多轮迭代
- 实时动作追踪
- 累积收益分析

### 3. 锦标赛 (Tournament)
多种策略之间的循环赛。

- 多策略对战
- 排名统计
- 对战热力图

### 4. 演化博弈 (Evolution)
基于复制者动态的群体演化模拟。

- 策略频率演化
- 合作率趋势
- 均衡状态分析

### 5. 空间博弈 (Spatial)
网格或网络拓扑上的空间博弈。

- 网格/网络拓扑
- 邻居互动
- 空间可视化

### 6. 人工社会 (Society)
基于Sugarscape的多智能体社会模拟。

- 人口动态
- 财富分布
- 基尼系数
- 合作演化

## 📁 项目结构

```
simulation_of_prisoner_dilemma/
├── web/                    # Web前端
│   ├── app.py             # Flask主应用
│   ├── api/               # RESTful API
│   ├── templates/         # HTML模板
│   └── static/            # CSS/JS资源
├── core/                   # 核心模拟引擎
│   ├── game.py            # 博弈逻辑
│   ├── evolution.py       # 演化算法
│   ├── spatial.py         # 空间博弈
│   └── society.py         # 人工社会
├── strategies/             # 博弈策略
│   ├── base.py            # 策略基类
│   ├── basic.py           # 基础策略
│   └── advanced.py        # 高级策略
├── viz/                    # 可视化模块
│   └── plots.py           # 图表生成
├── tests/                  # 测试文件
├── data/                   # 数据存储
├── docs/                   # 文档
├── config.yaml            # 全局配置
└── requirements.txt       # 依赖文件
```

## 🛠️ 技术栈

- **后端**：Python + Flask
- **前端**：HTML5 + CSS3 + JavaScript
- **可视化**：Plotly.js
- **数据处理**：NumPy, Pandas
- **图表**：Matplotlib (中文字体已配置)

## 🌐 部署到公网

### Render (推荐)

1. Fork 本仓库到您的 GitHub 账户
2. 在 [Render](https://render.com) 注册账号
3. 创建新的 Web Service，选择您的仓库
4. 配置：
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `cd web && gunicorn app:app`
5. 点击部署即可

### Railway

1. 在 [Railway](https://railway.app) 导入本仓库
2. 自动检测 Python 项目并部署
3. 获取公网URL即可访问

### PythonAnywhere（免费Python托管）

1. 在 [PythonAnywhere](https://www.pythonanywhere.com) 注册免费账号
2. 打开 **Consoles** → **Bash**，克隆仓库：
   ```bash
   git clone https://github.com/andereslee/simulation_of_prisoner_dilemma.git
   cd simulation_of_prisoner_dilemma
   pip install -r requirements.txt
   ```
3. 打开 **Web** 标签，点击 **Add a new web app**
4. 选择 **Manual configuration** → **Python 3.9**
5. 在 **Code** 部分：
   - **Source code**: `/home/yourusername/simulation_of_prisoner_dilemma`
   - **Working directory**: `/home/yourusername/simulation_of_prisoner_dilemma`
   - **WSGI configuration file**: 编辑该文件，替换内容为 `pythonanywhere_wsgi.py` 中的内容（记得修改 `username`）
6. 点击 **Reload** 即可访问

## 📝 配置说明

编辑 `config.yaml` 来自定义模拟参数：

```yaml
simulation:
  rounds: 100
  population_size: 100
  
payoff_matrix:
  R: 3  # 双方合作收益
  T: 5  # 背叛诱惑
  S: 0  # 受骗支付
  P: 1  # 双方背叛收益

strategies:
  - TitForTat
  - AlwaysCooperate
  - AlwaysDefect
  - GenerousTitForTat
```

## 🤝 参与贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建您的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

- 博弈论理论基础：Robert Axelrod 的囚徒困境研究
- 人工社会模型：Epstein & Axtell 的 Sugarscape

## 📧 联系方式

如有问题或建议，欢迎通过 GitHub Issues 联系我们。

---

**如果这个项目对您有帮助，请给个 ⭐ Star 支持一下！**
