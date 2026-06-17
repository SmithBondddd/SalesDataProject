# 📊 SalesDataProject: 销售数据处理引擎(Sales Data Processing Engine)

<a id="chinese-version"></a>

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-3.0.3%2B-green)
![Status](https://img.shields.io/badge/Status-MVP_Completed-success)

🌍 **[Read this in English](#english-version)**

## 📖 项目简介 (Introduction)

本项目是一个基于 Python 和 Pandas 构建的**离线自动化数据流转与批处理引擎**。
它的核心目标是解决非标准业务数据的自动化清洗、计算与持久化问题。本项目剥离了高度耦合的 UI 与硬编码，采用纯粹的后端引擎化设计，旨在展示现代数据工程中的高内聚、低耦合与防呆防御编程思想。

## 🎯 核心架构特性 (Architecture Features)
- 🔌 **配置驱动 (Data-Driven)**：完全摒弃路径与环境变量硬编码，基于 `json` 配置文件实现多环境一键动态切换。
- 📦 **高内聚引擎层 (Engine Layer)**：遵循单一职责原则 (SRP)，计算引擎与表现层彻底解耦，API 返回标准化的数据字典字典，杜绝位置依赖。
- 🛡️ **批处理防御系统 (Batch Resilience)**：内置工业级异常拦截器。支持多文件动态发现、单文件崩溃隔离保护，确保数据流水的稳定性。
- 📝 **黑匣子日志系统 (Logging System)**：基于 `logging` 模块二次封装，双轨输出（Console & File），实现精确到代码行号的状态追踪。

## 📂 目录架构 (Directory Structure)
```text
SalesDataProject/
├── data/               # 数据挂载中心 (已加入 .gitignore)
│   ├── raw/            # -> 拖入待处理的 CSV 原始文件
│   └── output/         # -> 引擎自动动态生成的报表文件夹
├── src/                # 核心业务逻辑代码包
│   ├── __init__.py     # 模块化声明
│   ├── engine.py       # (核心) OOP数据处理逻辑引擎 
│   └── logger.py       # 工业级日志配置器
├── config/             
│   └── settings.json   # 引擎行为配置文件
├── main.py             # 统一批处理调度入口
├── requirements.txt    # 依赖清单
└── README.md
```

## 🛠️ 使用指南 (Usage Guide)

本引擎采用极简的“无干预批处理”模式，您只需按以下四个步骤操作，即可完成整个数据流水线的运转。

### Step 1: 环境准备
- 确保您的机器已安装 Python 3.8 或更高版本。
- 在项目根目录下打开终端，安装项目所需的第三方依赖库：
``` 
pip install -r requirements.txt
```

### Step 2: 了解并调整配置 (可选)
- 本项目的核心路径已与代码完全解耦。您可以打开 `config/settings.json`查看或修改默认行为（默认开箱即用，无需修改）：

### Step 3: 投放数据与一键启动
- 投放数据：在备份好业务源数据的情况下，将您的数据（需为 .csv 格式，支持多文件并发）放入 data/raw/ 目录下。
- 启动引擎：在终端执行以下命令，引擎将自动接管后续的所有清洗与计算工作：

```
python main.py
```

### Step 4: 查收结构化报表

- 程序运行期间，控制台会实时打印标准工业级日志。运行结束后，请前往 data/output/ 目录，引擎会自动为 每一个 输入的源 CSV 文件创建一个同名的专属隔离文件夹（避免多文件输出同名覆盖），并在其中生成三份极具商业价值的结构化资产：
- 📄 `cleaned_data.xlsx`: 经过下单数量校验、无效订单过滤、格式标准化、金额混乱字段剔除后的纯净明细数据源。
- 📊 `regional_revenue.xlsx`: 按大区与日期维度动态二次聚合的核心营收指标看板数据。
- 🏆 `top_product.xlsx`: 按大区维度深入下钻并进行密集排名（Dense Rank）后筛选产出的 Top 1 营收贡献产品清单。
- 💡 批处理容错提示：得警惕数据工程中的脏数据风险。本引擎内部的 for 循环内置了异常拦截机制，若某一个 CSV 文件因格式极度损坏发生崩溃，引擎会记录 ERROR 级别日志并强行通过 continue 调向下一个文件，绝不会让单个文件的失败中断整夜的批处理任务。

## **⚠️ 警告 (Warning)**
本项目目前处于 **MVP（最小可行性产品）** 阶段，并不能处理所有类型的数据。

**数据表结构（Schema）强依赖**：当前的 `SalesDataEngine` 引擎底层逻辑与特定的业务场景高度绑定。您投放测试的 CSV 文件**必须包含以下标准列名**（即根目录/data/raw下存放的演示文档），否则底层的 Pandas 计算引擎将进行拦截并抛出 `KeyError` 异常：

- `order_date` (订单日期)
- `region` (销售大区)
- `quantity` (下单数量)
- `unit_price` / `price` (商品单价)
- `order_status` (订单状态)
- `transaction_id` (交易流水号)
- `product_name` (产品名称)

*如果您希望利用本框架清洗您自己的业务数据，请进入 `src/engine.py` 内部修改相应的硬编码列名，也可给邮件联系创作者*

## 📫 创作者联系方式：l1906249488@gmail.com

<br>
<br>
<hr>

<a id="english-version"></a>

# 📊 SalesDataProject: Sales Data Processing Engine

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-3.0.3%2B-green)
![Status](https://img.shields.io/badge/Status-MVP_Completed-success)

🌏 **[返回中文版 (Back to Chinese)](#chinese-version)**

## 📖 Introduction
This project is an **offline automated data pipeline and batch processing engine** built with Python and Pandas. 

Its core objective is to tackle the automated cleaning, calculation, and persistence of non-standard business data. By decoupling highly dependent UI components and hard-coded elements, this project adopts a pure backend engine-driven design. It aims to demonstrate the concepts of high cohesion, low coupling, and defensive programming in modern Data Engineering.

## 🎯 Architecture Features
- 🔌 **Data-Driven Configuration**: Abandons hard-coded paths and environment variables entirely. It relies on a `json` configuration file to achieve seamless, one-click dynamic environment switching.
- 📦 **High Cohesion Engine Layer**: Adheres to the Single Responsibility Principle (SRP). The computation engine is fully decoupled from the presentation layer. The API returns standardized data dictionaries, effectively eliminating positional dependencies.
- 🛡️ **Batch Resilience System**: Built-in industrial-grade exception interceptors. It supports the dynamic discovery of multiple files and isolated crash protection for individual files, ensuring the absolute stability of the data pipeline.
- 📝 **Black-Box Logging System**: A robust wrapper around the native `logging` module, providing dual-track output (Console & File) for precise state tracking down to the exact line of code.

## 📂 Directory Structure
```text
SalesDataProject/
├── data/               # Data mounting center (added to .gitignore)
│   ├── raw/            # -> Drop target for raw CSV files
│   └── output/         # -> Auto-generated structured report folders
├── src/                # Core business logic packages
│   ├── __init__.py     # Module declaration
│   ├── engine.py       # (Core) OOP data processing logic engine
│   └── logger.py       # Industrial-grade logger configurator
├── config/             
│   └── settings.json   # Engine behavior configuration file
├── main.py             # Unified batch scheduling & entry point
├── requirements.txt    # Dependency list
└── README.md
```

## 🛠️ Usage Guide

This engine adopts a minimalist "zero-intervention batch processing" mode. You only need to follow the 4 steps below to run the entire data pipeline.

### Step 1: Environment Setup

- Ensure your machine has Python 3.8 or higher installed.
- Open your terminal in the project root directory and install the required dependencies:
```
- pip install -r requirements.txt
```

### Step 3: Drop Data and Launch

- **Drop Data**: After backing up your original business data, place your target files (must be in `.csv` format; concurrent multi-file processing is supported) into the `data/raw/` directory.
- **Launch Engine**: Execute the following command in the terminal. The engine will automatically take over all subsequent cleaning and computation tasks:
```
python main.py
```

### Step 4: Retrieve Structured Reports

- During execution, the console will output standard industrial-grade logs in real time. Once finished, navigate to the `data/output/` directory. The engine will have automatically created an isolated, identically named folder for **each** input CSV file (preventing overwrite issues), generating three highly valuable structured data assets inside:
  - 📄 `cleaned_data.xlsx`: A pristine, detailed data source after removing invalid orders, standardizing formats, and stripping chaotic currency characters.
  - 📊 `regional_revenue.xlsx`: A core revenue metric dashboard, dynamically aggregated by region and date.
  - 🏆 `top_product.xlsx`: The Top 1 revenue-contributing product list, drilled down by region and filtered via Dense Rank logic.
- 💡 **Batch Fault Tolerance**: Beware of dirty data risks in Data Engineering. The internal `for` loop of this engine features a built-in exception interception mechanism. If a specific CSV file crashes due to severe format corruption, the engine will log an `ERROR` and force a `continue` to the next file, guaranteeing that a single file's failure will never interrupt the overnight batch process.

## **⚠️ Warning**

This project is currently in the **MVP (Minimum Viable Product)** stage and cannot process all types of generic data.

**Strict Schema Dependency**: The underlying logic of the `SalesDataEngine` is highly coupled with a specific business scenario. The CSV files you drop in for testing **must contain the following standard column names** (i.e., matching the demo document in `data/raw/`). Otherwise, the underlying Pandas computation engine will intercept the process and raise a `KeyError`:

- `order_date`
- `region`
- `quantity`
- `unit_price` / `price`
- `order_status`
- `transaction_id`
- `product_name`

*If you wish to utilize this framework to clean your own custom business data, please dive into `src/engine.py` to modify the hard-coded column names, or feel free to email the creator for collaboration.*

## 📫 Contact the Creator: l1906249488@gmail.com
