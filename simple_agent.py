"""
简单的 LangGraph Agent 示例
这个示例展示如何创建一个基本的 agent，它可以根据用户的问题选择合适的工具并执行
"""
import os
from typing import Annotated, TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

# 加载 .env 文件
load_dotenv()

# 定义 Agent 的状态
class AgentState(TypedDict):
    messages: Annotated[list, lambda x, y: x + y]
    question: str
    answer: str


# 定义工具节点 - 简单的计算器
def calculator_node(state: AgentState) -> AgentState:
    """简单的计算器工具"""
    messages = state["messages"]
    last_message = messages[-1]
    
    if isinstance(last_message, HumanMessage):
        question = last_message.content
        
        # 尝试从问题中提取数学表达式
        try:
            # 简单的数字提取和计算
            import re
            numbers = re.findall(r'\d+', question)
            if len(numbers) >= 2:
                num1, num2 = int(numbers[0]), int(numbers[1])
                
                if "加" in question or "+" in question or "加" in question:
                    result = num1 + num2
                elif "减" in question or "-" in question:
                    result = num1 - num2
                elif "乘" in question or "*" in question or "乘以" in question:
                    result = num1 * num2
                elif "除" in question or "/" in question or "除以" in question:
                    result = num1 / num2 if num2 != 0 else "不能除以零"
                else:
                    result = f"我不理解这个问题。提取到的数字: {numbers}"
                
                answer = f"计算结果: {num1} 和 {num2} 的运算结果是 {result}"
            else:
                answer = "我无法从问题中提取足够的数字来计算。"
        except Exception as e:
            answer = f"计算时出错: {str(e)}"
        
        return {
            "messages": [AIMessage(content=answer)],
            "question": question,
            "answer": answer
        }
    
    return state


# 定义 LLM 节点 - 支持 OpenAI 和 DeepSeek
def llm_node(state: AgentState) -> AgentState:
    """使用 LLM 处理一般问题"""
    # 支持不同的 API provider
    api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("BASE_URL")
    model = os.getenv("MODEL", "gpt-3.5-turbo")
    
    llm = ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=base_url,
        temperature=0
    )
    messages = state["messages"]
    
    response = llm.invoke(messages)
    
    return {
        "messages": [response],
        "question": state.get("question", ""),
        "answer": response.content
    }


# 定义路由函数 - 决定使用哪个工具
def route_question(state: AgentState) -> str:
    """根据问题类型路由到不同的处理节点"""
    messages = state["messages"]
    if not messages:
        return "llm"
    
    last_message = messages[-1]
    if isinstance(last_message, HumanMessage):
        question = last_message.content.lower()
        
        # 如果问题包含数学相关关键词，使用计算器
        math_keywords = ["计算", "算", "加", "减", "乘", "除", "+", "-", "*", "/"]
        if any(keyword in question for keyword in math_keywords):
            return "calculator"
    
    # 否则使用 LLM
    return "llm"


# 创建图
def create_agent_graph():
    """创建 LangGraph 工作流"""
    workflow = StateGraph(AgentState)
    
    # 添加节点
    workflow.add_node("calculator", calculator_node)
    workflow.add_node("llm", llm_node)
    
    # 添加入口点
    workflow.set_entry_point("calculator")
    
    # 根据路由函数决定下一步
    workflow.add_conditional_edges(
        "calculator",
        route_question,
        {
            "calculator": "calculator",
            "llm": "llm"
        }
    )
    
    # 添加终止边
    workflow.add_edge("llm", END)
    
    return workflow.compile()


def main():
    """主函数 - 运行 agent"""
    print("=" * 50)
    print("欢迎使用简单的 LangGraph Agent!")
    print("=" * 50)
    print("此 agent 可以处理：")
    print("1. 数学计算问题 (加、减、乘、除)")
    print("2. 一般对话问题")
    print("\n输入 'quit' 退出程序")
    print("=" * 50)
    
    # 检查 API Key（支持 API_KEY 和 OPENAI_API_KEY）
    api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("\n⚠️  未找到 API_KEY 或 OPENAI_API_KEY 环境变量")
        print("\n使用 DeepSeek:")
        print("  在 .env 文件中添加：")
        print("    API_KEY=sk-...")
        print("    BASE_URL=https://api.deepseek.com")
        print("    MODEL=deepseek-chat")
        print("\n使用 OpenAI:")
        print("  在 .env 文件中添加：")
        print("    OPENAI_API_KEY=sk-...")
        print("\n或者设置环境变量")
        return
    
    # 创建 graph
    graph = create_agent_graph()
    
    while True:
        try:
            # 获取用户输入
            user_input = input("\n你: ")
            
            if user_input.lower() in ['quit', 'exit', '退出']:
                print("再见!")
                break
            
            # 创建状态
            initial_state = {
                "messages": [HumanMessage(content=user_input)],
                "question": user_input,
                "answer": ""
            }
            
            # 运行 graph
            result = graph.invoke(initial_state)
            
            # 显示结果
            print(f"Agent: {result['answer']}")
            
        except KeyboardInterrupt:
            print("\n\n再见!")
            break
        except Exception as e:
            print(f"发生错误: {str(e)}")


if __name__ == "__main__":
    main()

