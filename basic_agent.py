"""
简单 LangGraph Agent 示例
演示如何使用 LangGraph 创建一个基础 agent
"""
import os
from typing import TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, END

# 加载 .env 文件
load_dotenv()

# 定义状态 - 存储对话消息
class GraphState(TypedDict):
    messages: list


def simple_agent_node(state: GraphState) -> GraphState:
    """简单的 agent 节点，调用 LLM 处理用户消息"""
    # 支持不同的 API provider
    api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("BASE_URL")  # 默认使用 OpenAI，DeepSeek 需要设置
    model = os.getenv("MODEL", "gpt-3.5-turbo")
    
    llm = ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=base_url,
        temperature=0.7
    )
    
    # 获取当前对话消息
    messages = state["messages"]
    
    # 调用 LLM 生成回复
    response = llm.invoke(messages)
    
    # 返回更新后的状态，添加 AI 的回复
    return {"messages": messages + [response]}


def main():
    """运行简单的 agent"""
    print("=" * 60)
    print("简单 LangGraph Agent 演示")
    print("=" * 60)
    print("\n输入你的问题，输入 'exit' 退出\n")
    
    # 检查 API Key
    api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  请设置 API_KEY 或 OPENAI_API_KEY 环境变量")
        print("\n使用 OpenAI:")
        print("  OPENAI_API_KEY=sk-...")
        print("\n使用 DeepSeek:")
        print("  API_KEY=sk-...")
        print("  BASE_URL=https://api.deepseek.com")
        print("  MODEL=deepseek-chat")
        return
    
    # 创建图
    workflow = StateGraph(GraphState)
    workflow.add_node("agent", simple_agent_node)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    
    graph = workflow.compile()
    
    # 运行交互式对话
    messages = []
    while True:
        try:
            user_input = input("你: ").strip()
            
            if user_input.lower() in ['exit', 'quit', '退出']:
                print("\n再见！")
                break
            
            if not user_input:
                continue
            
            # 创建新的状态，添加用户消息
            messages.append(HumanMessage(content=user_input))
            
            # 调用 graph
            result = graph.invoke({"messages": messages})
            messages = result["messages"]
            
            # 显示 AI 回复（最后一条消息）
            ai_message = messages[-1]
            print(f"\nAgent: {ai_message.content}\n")
            
        except KeyboardInterrupt:
            print("\n\n再见！")
            break
        except Exception as e:
            print(f"\n❌ 错误: {e}")
            messages = []  # 重置对话


if __name__ == "__main__":
    main()

