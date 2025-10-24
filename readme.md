📈 SimTradeLab 深测 Lab
开源量化交易策略回测框架，灵感源自 PTrade 事件驱动模型，提供轻量、清晰、可插拔的策略验证环境，助力量化研究者快速快速验证交易思路。
📌 项目简介
SimTradeLab 是一个专注于量化交易策略回测的开源工具，旨在降低量化策略开发门槛。无论是新手手入门还是老手优化策略，都能通过简洁的 API 快速实现想法验证。其核心优势包括：
事件驱动模型：模拟真实交易环境的事件触发机制
多数据源支持：集成 AkShare、Tushare 等主流财经数据源无缝集成
灵活扩展：支持自定义策略、指标和风险控制模块
可视化工具：内置回测结果分析与图表展示
双交互方式：提供 Python API 和 Web 可视化界面，满足不同场景需求
🚀 快速开始
安装方式
基础安装（核心功能）
bash
pip install simtradelab
完整安装（含数据源支持）
bash
pip install "simtradelab[data]"  # 支持AkShare、Tushare等数据源
开发环境（源码安装）
bash
# 克隆仓库
git clone https://github.com/kay-ou/SimTradeLab.git
cd SimTradeLab

# 用poetry管理依赖
poetry install --with data,dev,web
5 分钟上手指南
以下是一个简单的均线交叉策略示例，展示核心用法：
python
运行
from simtradelab import BacktestEngine, Context

def initialize(context: Context):
    """初始化策略参数"""
    context.set_param("stock_code", "600000.SH")  # 设置股票代码
    context.set_param("short_period", 5)          # 短期均线周期
    context.set_param("long_period", 20)          # 长期均线周期

def handle_bar(context: Context):
    """K线级别的策略逻辑"""
    # 获取历史数据
    df = context.get_history(
        code=context.params["stock_code"],
        count=context.params["long_period"],
        frequency="daily"
    )
    
    # 计算均线
    df["short_ma"] = df["close"].rolling(context.params["short_period"]).mean()
    df["long_ma"] = df["close"].rolling(context.params["long_period"]).mean()
    
    # 交易信号：短期均线上穿长期均线
    if df.iloc[-1]["short_ma"] > df.iloc[-1]["long_ma"] and \
       df.iloc[-2]["short_ma"] <= df.iloc[-2]["long_ma"]:
        context.order_percent(context.params["stock_code"], 0.9)  # 买入90%仓位
    
    # 交易信号：短期均线下穿长期均线
    elif df.iloc[-1]["short_ma"] < df.iloc[-1]["long_ma"] and \
         df.iloc[-2]["short_ma"] >= df.iloc[-2]["long_ma"]:
        context.order_close(context.params["stock_code"])  # 清仓

if __name__ == "__main__":
    # 初始化回测引擎
    engine = BacktestEngine(
        start_date="2023-01-01",
        end_date="2024-01-01",
        initial_cash=100000
    )
    
    # 运行回测
    engine.run(initialize, handle_bar)
    
    # 输出结果
    engine.print_results()
    engine.plot_results()  # 生成回测结果图表
📚 使用指南
核心功能
策略回测
支持日 / 分钟 / Tick 级别的历史数据回测
内置常见订单类型（市价单、限价单等）
自动计算收益、最大回撤、夏普比率等核心指标
数据源集成
本地 CSV 数据导入
AkShare/Tushare 实时数据接口（需额外配置）
自定义数据源扩展（通过BaseDataProvider接口）
CLI 工具
bash
# 查看帮助
simtradelab --help

# 运行策略文件
simtradelab run examples/moving_average_strategy.py

# 导出回测报告
simtradelab report --output results/202405_report.html
Web 可视化界面
bash
# 启动Web服务
python start_web.py
访问 http://localhost:8000 即可通过浏览器配置策略、查看回测结果。
文档资源
📖 API 完整参考 - 所有接口详细说明
📋 策略开发指南 - 从入门到进阶的策略编写教程
📊 数据格式说明 - 支持的数据类型与格式规范
🔧 技术指标说明 - 内置指标及使用方法
🤝 贡献指南
我们欢迎任何形式的社区贡献，无论是代码改进、文档完善还是问题反馈：
提交代码
Fork 本仓库
创建分支：git checkout -b feature/your-feature
提交遵循 Conventional Commits 规范的变更
推送分支并创建 Pull Request
反馈问题
功能建议：在 GitHub Issues 提交
Bug 报告：在 GitHub Issues 详细描述问题复现步骤
使用讨论：在 GitHub Discussions 交流经验
文档贡献
完善教程或 API 说明
补充策略案例（欢迎 PR 到 strategies/ 目录）
详细流程参见 贡献指南。
📌 版本与更新
最新版本：v1.1.1（查看 PyPI 获取最新版）
更新日志：CHANGELOG.md 记录所有版本变更
发布说明：每次发布均提供详细的功能说明与升级指南，参见 GitHub Releases
🙏 致谢
感谢 PTrade 提供的设计灵感
感谢 AkShare 和 Tushare 提供的数据源支持
感谢所有贡献者和用户的支持与反馈
📜 许可证
本项目采用 MIT 许可证，详见 LICENSE 文件。
