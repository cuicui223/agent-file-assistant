# Agent File Assistant

一个基于 Python 开发的简单 Agent 文件助手项目，用于练习 AI 应用开发中的 Python 工程化、工具封装、日志记录和基础 Agent 工具选择能力。

本项目适合作为 AI 应用开发、Agent 开发、大模型应用开发方向的入门作品集项目。

---

## 功能介绍

本项目目前支持：

* 读取本地 TXT / Markdown 文件
* 统计文本字符数和行数
* 分析 CSV 表格文件
* 调用大模型 API 生成文本总结
* 生成 Markdown 分析报告
* 使用 logging 记录运行日志
* 使用 ToolManager 管理工具
* 使用 SimpleAgent 根据用户输入选择工具

---

## 项目结构

```text
agent-file-assistant/
│
├── agent/
│   ├── __init__.py
│   ├── simple_agent.py
│   └── tool_manager.py
│
├── data/
│   ├── demo.txt
│   └── students.csv
│
├── tools/
│   ├── __init__.py
│   ├── BaseTool.py
│   ├── FileTool.py
│   ├── ExcelTool.py
│   └── LLMTool.py
│
├── .env.example
├── .gitignore
├── config.py
├── logger.py
├── main.py
├── requirements.txt
└── README.md
```

---

## 技术栈

* Python
* pandas
* requests
* python-dotenv
* logging
* pathlib
* 面向对象编程
* 简单 Agent 工具选择机制

---

## 环境准备

### 创建 Conda 环境

```bash
conda create -n agent_demo python=3.10
```

### 激活环境

```bash
conda activate agent_demo
```

### 安装依赖

```bash
pip install -r requirements.txt
```

---

## 环境变量配置

本项目使用 `.env` 保存 API Key。

请复制 `.env.example`，并重命名为 `.env`：

```bash
copy .env.example .env
```

然后在 `.env` 中填写自己的 API Key：

```env
DASHSCOPE_API_KEY=your_api_key_here
DASHSCOPE_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions
MODEL_NAME=qwen-plus
```

注意：

`.env` 文件包含敏感信息，不应该上传到 GitHub。

---

## 运行项目

在项目根目录执行：

```bash
python main.py
```

运行后可以输入：

### 读取文本文件

```text
读取 data/demo.txt
```

### 分析 CSV 文件

```text
分析 data/students.csv
```

### 退出程序

```text
exit
```

---

## 示例输出

```text
Agent 执行结果

选择工具：file_tool

工具输入：data/demo.txt

结果：

文件读取成功。

字符数：118

行数：4

文件内容：

这是一个 AI 应用开发练习项目。
目标是实现一个 Agent 文件助手。
它可以读取文件、分析文本、调用大模型并生成 Markdown 报告。
未来这个项目可以升级为 FastAPI 服务，也可以接入 RAG 和工具调用框架。
```

---

## 日志文件

项目运行日志会保存在：

```text
logs/app.log
```

日志用于记录：

* 程序启动
* 用户输入
* 工具调用
* 错误信息

---

## GitHub 上传注意事项

### 应该上传

```text
main.py
logger.py
config.py
requirements.txt
README.md
.env.example

agent/
tools/
data/
```

### 不应该上传

```text
.env

logs/

output/

__pycache__/

.vscode/
```

这些内容已经通过 `.gitignore` 忽略。

---

## 项目亮点

本项目已经包含 AI 应用开发中的基础工程能力：

* 使用类封装工具
* 使用统一的 ToolManager 管理工具
* 使用 Agent 根据任务自动选择工具
* 使用环境变量管理 API Key
* 使用 logging 记录程序运行过程
* 使用 GitHub 管理项目代码

---

## 后续优化方向

* [ ] BaseTool 抽象类
* [ ] ToolManager
* [ ] 真正的大模型 Tool Calling
* [ ] PDF 文件读取
* [ ] Excel 文件分析
* [ ] FastAPI 服务化
* [ ] LangChain 集成
* [ ] RAG 知识库
* [ ] Docker 部署

---

## 学习路线

```text
Python 工程化
        ↓
Tool Calling
        ↓
Agent
        ↓
FastAPI
        ↓
RAG
        ↓
Docker
        ↓
本地大模型部署
```

---

## License

This project is intended for learning and educational purposes.
