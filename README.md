# LangGraph Agent 学习项目

这是一个全面的 LangGraph Agent 学习项目，包含从基础到进阶的多个示例，帮助你理解 LangGraph 的核心概念。

## 📚 项目文件说明

### 1. `basic_agent.py` - 基础示例 ⭐ 入门首选
最简单的 LangGraph Agent 示例，展示：
- 如何定义状态 (`GraphState`)
- 如何创建节点
- 如何编译和运行图
- 基本的对话功能

### 2. `simple_agent.py` - 多工具 Agent
展示如何创建具有多个工具的 Agent：
- 数学计算节点
- LLM 对话节点
- 智能路由逻辑

### 3. `advanced_agent.py` - 进阶示例 🚀
完整的 LangGraph 应用，包含：
- 多节点工作流
- 条件路由
- 状态管理
- 对话记忆

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境

**推荐方式：使用 .env 文件**

创建 `.env` 文件（文件已被 .gitignore 忽略，不会被提交）：

在项目根目录创建文件：`.env`（注意文件名前面有点）

**支持 OpenAI 和 DeepSeek 两种 API！**

**使用 DeepSeek（推荐，更便宜）：**
```
API_KEY=sk-your-deepseek-key
BASE_URL=https://api.deepseek.com
MODEL=deepseek-chat
```

**使用 OpenAI：**
```
OPENAI_API_KEY=sk-your-openai-key
```

详细配置说明请查看 [DEEPSEEK_CONFIG.md](DEEPSEEK_CONFIG.md)

**或者使用环境变量：**

Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="your-api-key"
```

Linux/Mac:
```bash
export OPENAI_API_KEY='your-api-key'
```

### 3. 运行示例

```bash
# 运行基础示例
python basic_agent.py

# 运行进阶示例
python advanced_agent.py

# 运行多工具示例
python simple_agent.py
```

## 🎯 LangGraph 核心概念

### 1. 状态定义 (State)

```python
class GraphState(TypedDict):
    messages: list  # 消息列表
```

状态定义了整个工作流中数据的结构。

### 2. 节点 (Nodes)

节点是图的处理单元，每个节点接收状态并返回更新后的状态：

```python
def my_node(state: GraphState) -> dict:
    # 处理逻辑
    return {"messages": updated_messages}
```

### 3. 图编译 (Graph Compilation)

```python
workflow = StateGraph(GraphState)
workflow.add_node("node_name", my_node)
workflow.set_entry_point("node_name")
workflow.add_edge("node_name", END)

graph = workflow.compile()
```

### 4. 条件路由 (Conditional Edges)

```python
def route(state) -> str:
    # 根据状态返回下一个节点名称
    return "next_node"

workflow.add_conditional_edges(
    "current_node",
    route,
    {"next_node": "next_node"}
)
```

## 📖 使用示例

### 基础 Agent (`basic_agent.py`)

```bash
$ python basic_agent.py

你: 你好
🤖 Agent: 你好！很高兴见到你！

你: 今天天气怎么样？
🤖 Agent: 我没有实时天气数据...
```

### 进阶 Agent (`advanced_agent.py`)

```bash
$ python advanced_agent.py

你: 搜索 LangGraph 的信息
🤖 Agent: 🔍 搜索关键词 'LangGraph 的信息' 的结果：...

你: 总结一下
🤖 Agent: 📊 对话统计：对话轮数：2...
```

## 🎓 学习路径

### 初学者路径
1. 先运行 `basic_agent.py` 理解基础概念
2. 阅读代码，理解状态和节点的作用
3. 尝试修改代码，添加自己的逻辑

### 进阶路径
1. 研究 `advanced_agent.py` 的多节点设计
2. 理解条件路由的实现
3. 尝试添加新的节点和路由逻辑

## 🔧 核心概念详解

### 状态累积 (Annotated)

```python
from typing import Annotated
from langgraph.graph import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]  # 自动累积消息
```

### 内存检查点 (Checkpointing)

```python
from langgraph.checkpoint.memory import MemorySaver

memory = MemorySaver()
graph = workflow.compile(checkpointer=memory)
```

### 线程配置

```python
config = {"configurable": {"thread_id": "conversation_1"}}
result = graph.invoke(state, config=config)
```

## 📚 LangGraph vs 传统方法

### 传统方法：
- 简单的函数调用链
- 难以管理复杂状态
- 缺少工作流可视化

### LangGraph 优势：
- ✅ 清晰的状态管理
- ✅ 可视化工作流
- ✅ 灵活的节点路由
- ✅ 内置检查点和记忆
- ✅ 支持暂停和恢复

## 🛠️ 扩展建议

- [ ] 添加数据库节点，持久化对话历史
- [ ] 实现工具调用节点（Tool Calling）
- [ ] 添加流式输出支持
- [ ] 实现自定义的记忆管理
- [ ] 添加对话总结和归档功能
- [ ] 实现多 Agent 协作场景

## 📝 常见问题

### Q: 配置了 .env 但仍检测不到 API Key？
A: 可能是 BOM 字符问题，查看 [.env文件问题解决.md](.env文件问题解决.md)

### Q: 如何添加新的节点？
A: 定义节点函数，使用 `workflow.add_node("name", node_func)` 添加

### Q: 如何实现循环？
A: 使用 `add_edge("node", "node")` 让节点指向自己

### Q: 如何处理错误？
A: 可以使用 `try-except` 在节点中处理，或实现错误恢复节点

### Q: 如何使用 DeepSeek 而不是 OpenAI？
A: 在 `.env` 中配置 `API_KEY`、`BASE_URL` 和 `MODEL`，详见 [DEEPSEEK_CONFIG.md](DEEPSEEK_CONFIG.md)

## 🔗 参考资源

- [LangGraph 官方文档](https://langchain-ai.github.io/langgraph/)
- [LangChain 文档](https://python.langchain.com/)
- [LangGraph GitHub](https://github.com/langchain-ai/langgraph)

## 📄 License

MIT License - 自由学习和使用

