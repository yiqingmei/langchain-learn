"""
快速检查环境配置和导入
"""
import sys
from dotenv import load_dotenv
import os

# 加载 .env 文件
load_dotenv()

def check_imports():
    """检查必要的导入"""
    print("检查导入...")
    
    try:
        import langchain
        print(f"✅ langchain {langchain.__version__}")
    except ImportError:
        print("❌ langchain 未安装")
        return False
    
    try:
        import langchain_openai
        print(f"✅ langchain-openai")
    except ImportError:
        print("❌ langchain-openai 未安装")
        return False
    
    try:
        import langgraph
        print(f"✅ langgraph")
    except ImportError:
        print("❌ langgraph 未安装")
        return False
    
    try:
        from langchain_openai import ChatOpenAI
        from langchain_core.messages import HumanMessage
        from langgraph.graph import StateGraph, END
        print("✅ 所有核心模块导入成功")
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        return False
    
    return True


def check_api_key():
    """检查 API Key 和配置"""
    api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("BASE_URL", "未设置")
    model = os.getenv("MODEL", "未设置")
    
    print("\n📋 当前配置：")
    print("=" * 70)
    
    if api_key:
        # 判断使用的是哪种配置
        if os.getenv("API_KEY"):
            provider = "DeepSeek"
            if base_url == "https://api.deepseek.com" or "deepseek" in base_url.lower():
                provider = "DeepSeek"
            else:
                provider = f"自定义 ({base_url})"
        elif os.getenv("OPENAI_API_KEY"):
            provider = "OpenAI"
        else:
            provider = "未知"
        
        print(f"✅ API Key: 已设置 ({api_key[:15]}...)")
        print(f"   提供商: {provider}")
        
        if base_url != "未设置":
            print(f"   BASE_URL: {base_url}")
        
        if model != "未设置":
            print(f"   MODEL: {model}")
        else:
            print(f"   MODEL: 使用默认值")
        
        print("=" * 70)
        return True
    else:
        print("⚠️  API Key 未设置")
        print("=" * 70)
        print("\n📝 配置方法（选择一种）：")
        print("\n【方法 1：使用 DeepSeek（推荐）】")
        print("  在 .env 文件中添加：")
        print("    API_KEY=sk-your-deepseek-key")
        print("    BASE_URL=https://api.deepseek.com")
        print("    MODEL=deepseek-chat")
        
        print("\n【方法 2：使用 OpenAI】")
        print("  在 .env 文件中添加：")
        print("    OPENAI_API_KEY=sk-your-openai-key")
        
        print("\n💡 提示：创建 .env 文件后重新运行此脚本")
        print("=" * 70)
        return False


def check_files():
    """检查项目文件"""
    print("\n检查项目文件...")
    
    files = [
        "basic_agent.py",
        "advanced_agent.py",
        "simple_agent.py",
        "requirements.txt",
        "README.md"
    ]
    
    import os
    all_exist = True
    for file in files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} 不存在")
            all_exist = False
    
    return all_exist


def main():
    """主函数"""
    print("=" * 70)
    print("🔍 LangGraph Agent 环境检查")
    print("=" * 70)
    print()
    
    # 检查 Python 版本
    print(f"Python 版本: {sys.version}")
    print()
    
    # 检查导入
    imports_ok = check_imports()
    print()
    
    # 检查 API Key
    api_key_ok = check_api_key()
    print()
    
    # 检查文件
    files_ok = check_files()
    print()
    
    # 总结
    print("=" * 70)
    if imports_ok and files_ok:
        print("✅ 环境配置完成！")
        if api_key_ok:
            provider = ""
            if os.getenv("API_KEY"):
                base_url = os.getenv("BASE_URL", "")
                if "deepseek" in base_url.lower():
                    provider = " (使用 DeepSeek)"
                else:
                    provider = " (使用自定义 API)"
            elif os.getenv("OPENAI_API_KEY"):
                provider = " (使用 OpenAI)"
            
            print(f"✅ 所有检查通过，可以开始使用了！{provider}")
            print("\n🚀 运行以下命令开始：")
            print("  python basic_agent.py")
            print("  或")
            print("  python run_example.py")
        else:
            print("⚠️  还需要设置 API Key")
            print("\n💡 需要帮助？查看文档：")
            print("  - 快速配置: QUICK_SETUP.md")
            print("  - 详细说明: DEEPSEEK_CONFIG.md")
    else:
        print("❌ 还有问题需要解决")
    print("=" * 70)


if __name__ == "__main__":
    main()

