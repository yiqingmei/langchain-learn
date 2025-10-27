# 🚀 快速开始指南

## 第一步：设置 API Key

有两种方式设置 API Key：

### 方法 1：使用 .env 文件（推荐）⭐

1. 在项目根目录创建 `.env` 文件
2. 添加以下内容：
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```
3. 将 `sk-your-actual-api-key-here` 替换为你的实际 API Key

详细说明请查看 [ENV_SETUP.md](ENV_SETUP.md)

### 方法 2：设置环境变量

#### Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

#### Windows CMD:
```cmd
set OPENAI_API_KEY=your-api-key-here
```

#### Linux/Mac:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

## 第二步：运行示例

### 方法 1：使用快速启动脚本（推荐）

```bash
python run_example.py
```

然后根据菜单选择要运行的示例。

### 方法 2：直接运行特定示例

#### 基础示例（最简单，推荐从这里开始）
```bash
python basic_agent.py
```

#### 进阶示例（多节点工作流）
```bash
python advanced_agent.py
```

## 示例对话

### 基础 Agent

```
你: 你好
🤖 Agent: 你好！很高兴见到你！

你: 介绍一下 Python
🤖 Agent: Python 是一种...
```

### 进阶 Agent（支持搜索和总结）

```
你: 搜索机器学习
🤖 Agent: 🔍 搜索关键词 '机器学习' 的结果：...

你: 总结一下
🤖 Agent: 📊 对话统计：
          - 对话轮数：2
          - 你是一个很有趣的对话伙伴！
```

## 常见问题

### Q: 提示 "未设置 OPENAI_API_KEY"
A: 请按照上面的步骤设置环境变量

### Q: 导入错误
A: 确保已安装所有依赖：
```bash
pip install -r requirements.txt
```

### Q: 如何停止程序？
A: 输入 `exit` 或 `quit`，或按 `Ctrl+C`

## 下一步

1. **阅读代码**: 打开 `basic_agent.py` 理解基础结构
2. **修改代码**: 尝试添加自己的节点和逻辑
3. **学习进阶**: 研究 `advanced_agent.py` 的多节点设计
4. **查看文档**: 阅读 `README.md` 了解更多细节

祝你学习愉快！🎉

