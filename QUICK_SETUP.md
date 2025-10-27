# ⚡ 快速配置指南

## 🎯 使用 DeepSeek API

如果你想使用 DeepSeek API，在 `.env` 文件中添加以下内容：

```bash
API_KEY=sk-your-deepseek-api-key
BASE_URL=https://api.deepseek.com
MODEL=deepseek-chat
```

### 为什么选择 DeepSeek？

- ✅ **更便宜**：比 OpenAI 便宜很多
- ✅ **兼容 OpenAI API**：代码无需修改
- ✅ **中文友好**：对中文支持很好
- ✅ **速度快**：响应迅速

### 快速配置步骤

1. **创建 .env 文件**（如果还没有）

   在项目根目录创建 `.env` 文件

2. **添加配置**

   打开 `.env`，添加：

   ```bash
   API_KEY=你的deepseek密钥
   BASE_URL=https://api.deepseek.com
   MODEL=deepseek-chat
   ```

3. **获取 API Key**

   - 访问 https://platform.deepseek.com/
   - 注册/登录
   - 创建 API Key
   - 复制到 `.env` 文件

4. **验证配置**

   ```bash
   python check_setup.py
   ```

5. **运行程序**

   ```bash
   python basic_agent.py
   ```

## 📊 配置对比

| 配置项 | DeepSeek | OpenAI |
|--------|----------|--------|
| API_KEY | 必需 | - |
| OPENAI_API_KEY | - | 必需 |
| BASE_URL | https://api.deepseek.com | https://api.openai.com |
| MODEL | deepseek-chat | gpt-3.5-turbo |
| 成本 | 低 | 中等 |

## 💡 更多信息

- [完整配置指南](DEEPSEEK_CONFIG.md)
- [项目 README](README.md)
- [快速开始](QUICKSTART.md)

