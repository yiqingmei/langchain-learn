"""
快速运行不同示例的脚本
"""
import sys
import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

def show_menu():
    """显示菜单"""
    print("\n" + "=" * 70)
    print("🎯 LangGraph Agent 示例选择")
    print("=" * 70)
    print("\n请选择要运行的示例：")
    print("1. basic_agent.py - 基础示例（推荐初学者）")
    print("2. advanced_agent.py - 进阶示例（多节点工作流）")
    print("3. simple_agent.py - 多工具 Agent")
    print("4. 查看所有文件")
    print("0. 退出")
    print("\n" + "-" * 70)


def check_api_key():
    """检查 API Key"""
    api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("\n⚠️  警告: 未设置 API_KEY 或 OPENAI_API_KEY")
        print("\n请设置 API Key（选择一种）：")
        print("\n【使用 DeepSeek】")
        print("  在 .env 文件中添加：")
        print("    API_KEY=sk-your-key")
        print("    BASE_URL=https://api.deepseek.com")
        print("    MODEL=deepseek-chat")
        print("\n【使用 OpenAI】")
        print("  在 .env 文件中添加：")
        print("    OPENAI_API_KEY=sk-your-key")
        return False
    
    provider = "OpenAI" if os.getenv("OPENAI_API_KEY") else "DeepSeek"
    print(f"\n✅ 已检测到 API Key (使用 {provider})")
    return True


def main():
    """主函数"""
    while True:
        show_menu()
        choice = input("请输入选项 (0-4): ").strip()
        
        if choice == "0":
            print("\n👋 再见！")
            break
        elif choice == "1":
            print("\n🚀 运行基础示例...\n")
            if check_api_key():
                import basic_agent
                basic_agent.main()
        elif choice == "2":
            print("\n🚀 运行进阶示例...\n")
            if check_api_key():
                import advanced_agent
                advanced_agent.main()
        elif choice == "3":
            print("\n🚀 运行多工具示例...\n")
            if check_api_key():
                import simple_agent
                simple_agent.main()
        elif choice == "4":
            print("\n📁 项目文件列表：")
            print("- basic_agent.py (基础示例)")
            print("- advanced_agent.py (进阶示例)")
            print("- simple_agent.py (多工具 Agent)")
            print("- requirements.txt (依赖列表)")
            print("- README.md (项目说明)")
            print("- run_example.py (本脚本)")
        else:
            print("\n❌ 无效选项，请重新选择")
        
        input("\n按 Enter 继续...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 再见！")

