# 🤖 扫地机器人智能客服系统

基于 **RAG（检索增强生成）** + **ReAct Agent** 构建的扫地机器人专业智能客服系统，集成大语言模型、向量检索、工具调用和动态提示词切换能力，提供产品问答、故障排除、使用报告生成等一站式客服服务。

## ✨ 功能特性

- **智能问答** — 基于向量库（ChromaDB）检索产品知识，精准回答扫地机器人相关问题
- **故障排除与维护保养** — 从知识库中检索专业建议，给出针对性解决方案
- **天气感知建议** — 自动获取用户所在城市天气，判断是否适合使用机器人
- **个人使用报告** — 查询用户使用记录，动态切换提示词，生成 Markdown 格式的使用报告与保养建议
- **流式输出** — 支持实时流式响应，用户无需等待完整生成

## 🧠 技术架构

```
用户输入
  │
  ▼
Streamlit 前端 ◄──── 流式响应
  │
  ▼
ReAct Agent（思考 → 行动 → 观察 → 再思考）
  │
  ├─── rag_summarize ────► ChromaDB 向量检索
  ├─── get_weather ──────► 城市天气查询
  ├─── get_user_location ─► 用户定位
  ├─── get_user_id ──────► 用户身份识别
  ├─── get_current_month ─► 时间感知
  ├─── fetch_external_data ► 外部数据源查询（CSV）
  └─── file_context_for_report ──► 提示词动态切换
  │
  ▼
GLM-5（智谱AI）大语言模型
```

### 核心技术点

| 模块 | 技术方案 |
|------|----------|
| 大语言模型 | 智谱AI GLM-5 + Embedding-3 |
| 向量数据库 | ChromaDB |
| Agent 框架 | LangChain ReAct Agent |
| 中间件机制 | 工具监控 + 日志记录 + 动态提示词切换 |
| 前端界面 | Streamlit |
| 知识库 | PDF/TXT 文档自动分块向量化 |
| 数据去重 | MD5 文件指纹校验 |

## 📁 项目结构

```
├── app.py                  # Streamlit 前端入口
├── config/                 # 配置文件（YAML）
│   ├── agent.yml           #   Agent 配置
│   ├── chroma.yml          #   向量库配置
│   ├── model.yml           #   模型 API 配置
│   └── prompts.yml         #   提示词路径配置
├── data/                   # 知识库数据
│   ├── external/records.csv          # 用户使用记录
│   ├── 扫地机器人100问.pdf            # 产品问答知识
│   ├── 故障排除.txt                  # 故障排除手册
│   ├── 维护保养.txt                  # 维护保养指南
│   └── 选购指南.txt                  # 选购建议
├── prompts/                # 提示词模板
│   ├── main_prompt.txt     #   主系统提示词
│   ├── rag_summarize.txt   #   RAG 检索提示词
│   └── report_prompt.txt   #   报告生成提示词
├── agent/                  # ReAct Agent
│   ├── react_agent.py      #   Agent 核心实现
│   └── tools/              #   工具集 + 中间件
├── rag/                    # RAG 检索服务
│   ├── rag_service.py      #   RAG 服务
│   ├── vector_store.py     #   向量存储
│   └── chroma_db/          #   ChromaDB 持久化目录
├── model/
│   └── factory.py          #   模型工厂（Chat + Embedding）
└── utils/                  # 工具模块
    ├── config_handle.py    #   配置加载器
    ├── file_handle.py      #   文件处理
    ├── logger_handle.py    #   日志模块
    ├── path_tool.py        #   路径工具
    └── prompt_loader.py    #   提示词加载器
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

编辑 `config/model.yml`，填入你的智谱AI API Key：

```yaml
Api_Key: your_api_key_here
```

### 3. 启动应用

```bash
streamlit run app.py
```

## 💬 使用示例

- *"扫地机器人怎么保养？"*
- *"扫地机器人不能开机了怎么办？"*
- *"今天天气适不适合用扫地机器人？"*
- *"帮我生成一份使用报告"*
- *"扫地机器人和扫拖一体机怎么选？"*

## 📄 License

MIT
