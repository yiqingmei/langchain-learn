# 🔧 DeepSeek API 配置指南

本项目支持使用 **DeepSeek** 和 **OpenAI** 两种 API。

## 🚀 快速开始

### 方式 1: 使用 DeepSeek（推荐）

在 `.env` 文件中配置：

```bash
# DeepSeek 配置
API_KEY=sk-your-deepseek-api-key
BASE_URL=https://api.deepseek.com
MODEL=deepseek-chat
```

### 方式 2: 使用 OpenAI

```bash
# OpenAI 配置
OPENAI_API_KEY=sk-your-openai-api-key
# BASE_URL 留空（默认使用 OpenAI）
# MODEL=gpt-3.5-turbo (默认)
```

## 📝 详细配置步骤

### 步骤 1: 创建 .env 文件

在项目根目录创建 `.env` 文件：

**Windows:**
```powershell
@"
API_KEY=sk-your-key-here
BASE_URL=https://api.deepseek.com
MODEL=deepseek-chat
"@ | Out-File -FilePath .env -Encoding utf8
```

**Linux/Mac:**
```bash
cat > .env << EOF
API_KEY=sk-your-key-here
BASE_URL=https://api.deepseek.com
MODEL=deepseek-chat
EOF
```

### 步骤 2: 修改配置值

用你的实际 API Key 替换 `sk-your-key-here`

**获取 DeepSeek API Key:**
1. 访问 https://platform.deepseek.com/
2. 注册或登录
3. 进入 API Keys 页面
4. 创建新的 API Key
5. 复制并粘贴到 `.env` 文件

## 🔍 配置参数说明

| 参数 | 说明 | 默认值 | 是否必需 |
|------|------|--------|----------|
| `API_KEY` | API 密钥 | - | ✅ 必需 |
| `OPENAI_API_KEY` | OpenAI API 密钥（兼容） | - | ⚠️ 与 API_KEY 二选一 |
| `BASE_URL` | API 基础 URL | https://api.openai.com | ❌ 可选 |
| `MODEL` | 模型名称 | gpt-3.5-turbo | ❌ 可选 |

### 支持的模型

**DeepSeek:**
- `deepseek-chat` (推荐)
- `deepseek-coder`

**OpenAI:**
- `gpt-3.5-turbo`
- `gpt-4`
- `gpt-4-turbo`

## 💡 完整配置示例

### DeepSeek 配置示例

```bash
# .env 文件内容
API_KEY=sk-1234567890abcdef
BASE_URL=https://api.deepseek.com
MODEL=deepseek-chat
```

### OpenAI 配置示例

```bash
# .env 文件内容
OPENAI_API_KEY=sk-proj-1234567890abcdef
# BASE_URL 不设置，使用默认值
MODEL=gpt-3.5-turbo
```

## 🧪 验证配置

运行检查脚本：

```bash
python check_setup.py
```

或直接运行示例：

```bash
python basic_agent.py
```

## ❓ 常见问题

### Q: 如何切换不同的 API Provider？

A: 只需要修改 `.env` 文件中的 `BASE_URL` 即可：

```bash
# 使用 DeepSeek
BASE_URL=https://api.deepseek.com

# 使用 OpenAI（默认）
BASE_URL=https://api.openai.com
```

### Q: 可以同时配置两个 API 吗？

A: 可以，但程序会按优先级使用：
1. 优先使用 `API_KEY`
2. 如果没有，使用 `OPENAI_API_KEY`

### Q: 如何测试配置是否正确？

A: 运行 `python check_setup.py`，如果看到 "API Key 已设置" 说明配置成功。

### Q: BASE_URL 必须配置吗？

A: 如果使用 OpenAI（默认），不需要配置 `BASE_URL`。只有使用 DeepSeek 或其他兼容 OpenAI API 的服务时才需要设置。

## 🔄 切换 API Provider

### 从 OpenAI 切换到 DeepSeek

1. 编辑 `.env` 文件
2. 修改或添加以下内容：
   ```
   API_KEY=sk-your-deepseek-key
   BASE_URL=https://api.deepseek.com
   MODEL=deepseek-chat
   ```
3. 保存文件
4. 重新运行程序

### 从 DeepSeek 切换回 OpenAI

1. 编辑 `.env` 文件
2. 修改为：
   ```
   OPENAI_API_KEY=sk-your-openai-key
   # 删除或注释掉 BASE_URL
   # MODEL=gpt-3.5-turbo
   ```
3. 保存文件
4. 重新运行程序

## 📊 价格对比

| Provider | 模型 | 每 1M 输入 tokens | 每 1M 输出 tokens |
|----------|------|-------------------|-------------------|
| DeepSeek | deepseek-chat | ¥0.14 | ¥0.28 |
| OpenAI | gpt-3.5-turbo | ¥0.50 | ¥1.50 |
| OpenAI | gpt-4 | ¥30.00 | ¥60.00 |

*价格可能会有变化，请以官网为准*

## ✨ 推荐配置

**初学者/个人项目：**
```bash
API_KEY=sk-your-deepseek-key
BASE_URL=https://api.deepseek.com
MODEL=deepseek-chat
```

**需要更高质量：**
```bash
OPENAI_API_KEY=sk-your-openai-key
MODEL=gpt-4
```

**追求性价比：**
```bash
API_KEY=sk-your-deepseek-key
BASE_URL=https://api.deepseek.com
MODEL=deepseek-chat
```

---

📚 更多信息请参考 [README.md](README.md)

