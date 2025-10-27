"""
快速检查环境配置和导入
"""
import sys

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
    """检查 API Key"""
    import os
    api_key = os.getenv("OPENAI_API_KEY")
    
    if api_key:
        print(f"\n✅ API Key 已设置: {api_key[:10]}...")
        return True
    else:
        print("\n⚠️  API Key 未设置")
        print("请设置环境变量：")
        print("  Windows: $env:OPENAI_API_KEY='your-key'")
        print("  Linux/Mac: export OPENAI_API_KEY='your-key'")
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
            print("✅ 所有检查通过，可以开始使用了！")
            print("\n运行以下命令开始：")
            print("  python basic_agent.py")
            print("  或")
            print("  python run_example.py")
        else:
            print("⚠️  还需要设置 API Key")
    else:
        print("❌ 还有问题需要解决")
    print("=" * 70)


if __name__ == "__main__":
    main()

