"""
进阶 LangGraph Agent 示例
展示多节点、状态管理和复杂的工作流
"""
import os
from typing import Literal
from typing_extensions import TypedDict, Annotated
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

# 加载 .env 文件
load_dotenv()


# 定义状态
class AgentState(TypedDict):
    messages: list  # 对话消息列表
    turn_count: int  # 追踪对话轮数


def search_node(state: AgentState) -> dict:
    """搜索节点 - 模拟搜索功能"""
    messages = state["messages"]
    last_message = messages[-1]
    
    # 模拟搜索结果
    query = last_message.content if isinstance(last_message, HumanMessage) else ""
    search_result = f"🔍 搜索关键词 '{query}' 的结果：\n" \
                    f"根据模拟搜索结果，这是一个关于 {query} 的通用问题。"
    
    return {
        "messages": messages + [AIMessage(content=search_result)]
    }


def llm_node(state: AgentState) -> dict:
    """LLM 节点 - 调用大语言模型"""
    # 支持不同的 API provider
    api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("BASE_URL")
    model = os.getenv("MODEL", "gpt-3.5-turbo")
    
    llm = ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=base_url,
        temperature=0.7
    )
    
    # 添加系统提示
    messages = state["messages"]
    if not any(isinstance(msg, SystemMessage) for msg in messages):
        messages = [SystemMessage(content="你是一个友好的助手。")] + messages
    
    # 调用 LLM
    response = llm.invoke(messages)
    
    return {
        "messages": messages + [response],
        "turn_count": state.get("turn_count", 0) + 1
    }


def summarizer_node(state: AgentState) -> dict:
    """总结节点 - 对话总结"""
    turn_count = state.get("turn_count", 0)
    
    summary = f"📊 对话统计：\n" \
              f"- 对话轮数：{turn_count}\n" \
              f"- 你是一个很有趣的对话伙伴！"
    
    return {
        "messages": state["messages"] + [AIMessage(content=summary)]
    }


def route_decision(state: AgentState) -> Literal["search", "llm", "summarizer"]:
    """路由决策函数 - 根据输入决定使用哪个节点"""
    messages = state["messages"]
    if not messages:
        return "llm"
    
    last_message = messages[-1]
    if isinstance(last_message, HumanMessage):
        content = last_message.content.lower()
        
        # 如果包含搜索关键词
        if any(keyword in content for keyword in ["搜索", "search", "查找", "find"]):
            return "search"
        
        # 如果请求总结
        if any(keyword in content for keyword in ["总结", "总结一下", "总结对话"]):
            return "summarizer"
    
    # 默认使用 LLM
    return "llm"


def main():
    """主函数"""
    print("=" * 70)
    print("🎯 进阶 LangGraph Agent - 多节点工作流演示")
    print("=" * 70)
    print("\n功能提示：")
    print("1. 普通问题 - 直接提问，会被 LLM 处理")
    print("2. 搜索模式 - 输入包含 '搜索' 或 'search' 的问题")
    print("3. 获取总结 - 输入 '总结一下' 获取对话统计")
    print("\n输入 'exit' 退出\n")
    
    # 检查 API Key
    api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ 请设置 API_KEY 或 OPENAI_API_KEY 环境变量")
        print("\n使用 OpenAI:")
        print("  OPENAI_API_KEY=sk-...")
        print("\n使用 DeepSeek:")
        print("  API_KEY=sk-...")
        print("  BASE_URL=https://api.deepseek.com")
        print("  MODEL=deepseek-chat")
        return
    
    # 创建图
    workflow = StateGraph(AgentState)
    
    # 添加节点
    workflow.add_node("search", search_node)
    workflow.add_node("llm", llm_node)
    workflow.add_node("summarizer", summarizer_node)
    
    # 添加入口点
    workflow.set_entry_point("llm")
    
    # 添加条件边 - 根据决策函数路由
    workflow.add_conditional_edges(
        "llm",
        route_decision,
        {
            "search": "search",
            "llm": END,
            "summarizer": "summarizer"
        }
    )
    
    # 添加总结到 LLM 的边
    workflow.add_edge("search", END)
    workflow.add_edge("summarizer", END)
    
    # 编译图（带内存检查点）
    memory = MemorySaver()
    graph = workflow.compile(checkpointer=memory)
    
    # 运行交互式对话
    config = {"configurable": {"thread_id": "1"}}
    
    # 初始化状态
    current_state = {"messages": [], "turn_count": 0}
    
    print("💬 开始对话...\n")
    
    while True:
        try:
            user_input = input("你: ").strip()
            
            if user_input.lower() in ['exit', 'quit', '退出']:
                print("\n👋 再见！")
                break
            
            if not user_input:
                continue
            
            # 添加用户消息到当前状态
            current_state["messages"].append(HumanMessage(content=user_input))
            
            # 调用 graph
            result = graph.invoke(current_state, config=config)
            
            # 更新当前状态
            current_state = result
            
            # 显示最后一条消息
            if result.get("messages"):
                ai_message = result["messages"][-1]
                if isinstance(ai_message, AIMessage):
                    print(f"\n🤖 Agent: {ai_message.content}\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 再见！")
            break
        except Exception as e:
            print(f"\n❌ 错误: {e}")
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    main()

