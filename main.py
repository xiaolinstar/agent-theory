# -*- coding: utf-8 -*-
"""
Agent Theory 项目入口点
演示AI Agent的核心概念和原理
"""
import os
from dotenv import load_dotenv

from model.llm_decision_maker import LLMDecisionMaker
from model.simple_agent import Agent, get_current_project_files, list_directory_files, read_projects

# 加载环境变量
load_dotenv()

def run_core_concepts_demo():
    """
    运行AI Agent核心概念演示
    """
    try:
        from examples.main_demo import main as run_demo
        run_demo()
    except ImportError as e:
        print(f"无法运行核心概念演示: {e}")
        print("请确保已创建examples目录和相关文件")
        print()

def run_oop_demo():
    """
    运行面向对象架构演示
    """
    try:
        from examples.oop_demo import main as run_demo
        run_demo()
    except ImportError as e:
        print(f"无法运行面向对象演示: {e}")
        print("请确保已创建examples目录和相关文件")
        print()

def run_advanced_oop_demo():
    """
    运行高级面向对象架构演示
    """
    try:
        from examples.advanced_oop_demo import main as run_demo
        run_demo()
    except ImportError as e:
        print(f"无法运行高级面向对象演示: {e}")
        print("请确保已创建examples目录和相关文件")
        print()

def run_original_example():
    """
    运行原始Agent示例
    """
    print("=== SimpleAgent 示例程序 ===")
    print("演示Agent的技术原理：工具注册、动态调用和大模型API决策")
    print()

    # 1. 创建Agent实例
    agent = Agent()
    print("1. 创建SimpleAgent实例")

    # 2. 注册工具到Agent中
    print("\n2. 注册工具到Agent中:")
    agent.register_tool(
        "get_current_project_files",
        get_current_project_files,
        "获取当前项目目录下的所有文件"
    )
    print(f"   - 注册工具: get_current_project_files")

    agent.register_tool(
        "list_directory_files",
        list_directory_files,
        "列出指定目录中的文件和子目录"
    )
    print(f"   - 注册工具: list_directory_files")

    agent.register_tool(
        "read_projects",
        read_projects,
        "读取指定目录下的项目文件"
    )
    print(f"   - 注册工具: read_projects")

    # 显示所有已注册的工具
    print(f"\n   已注册的工具: {agent.get_available_tools()}")

    # 3. 使用真实大模型API进行决策
    print("\n3. 使用真实大模型API进行决策:")
    try:
        llm_decision_maker = LLMDecisionMaker()
        print("   - 成功初始化大模型决策器")
    except ValueError as e:
        print(f"   - 错误: {e}")
        print("   - 请确保在.env文件中设置了正确的OPENAI_API_KEY")
        return

    # 4. 演示不同的用户查询和Agent的响应
    user_queries = [
        "显示当前项目的所有文件",
        "今天星期几",
        "列出./目录的文件",
    ]

    for i, query in enumerate(user_queries, 1):
        print(f"\n--- 示例 {i}: 用户查询 - '{query}' ---")

        # 使用真实大模型API分析用户意图
        decision = llm_decision_maker.decide_tool(query, agent.get_available_tools(), agent.get_all_tools_info())
        print(f"   大模型决策结果: {decision}")

        if decision["tool_name"]:
            print(f"   准备调用工具: {decision['tool_name']}")
            print(f"   工具参数: {decision['arguments']}")
            
            # 动态执行工具
            try:
                result = agent.execute_tool(decision["tool_name"], **decision["arguments"])
                print(f"   工具执行结果: {result}")
            except Exception as e:
                print(f"   工具执行错误: {e}")
        else:
            print("   未找到合适的工具")

    # 5. 展示Agent技术原理
    print("\n" + "=" * 60)
    print("AGENT 技术原理解析:")
    print("=" * 60)
    print("1. 工具注册机制:")
    print("   - Agent通过register_tool方法将工具函数注册到内部字典")
    print("   - 每个工具都有名称、函数对象和描述")
    print("   - 这样Agent就能知道有哪些可用的工具")

    print("\n2. 动态函数调用:")
    print("   - execute_tool方法接收工具名称和参数")
    print("   - 通过字典查找获取对应的函数对象")
    print("   - 使用**kwargs动态传递参数并执行函数")
    print("   - 这是实现动态执行的核心机制")

    print("\n3. 大模型API决策:")
    print("   - 使用真实的大模型API分析用户输入")
    print("   - 模型根据工具描述和用户意图选择合适的工具")
    print("   - 返回工具名称和参数供Agent执行")

    print("\n4. 工作流程:")
    print("   用户输入 → 大模型API分析 → 工具选择 → 参数确定 → 动态执行 → 返回结果")

    print("\n5. 核心优势:")
    print("   - 可扩展性: 可以随时注册新工具")
    print("   - 灵活性: 动态调用机制支持任意工具")
    print("   - 智能性: 真实LLM使Agent能智能选择工具")

    print("\n6. API Key配置:")
    print("   - API Key存储在.env文件中")
    print("   - 通过环境变量加载，避免泄露风险")
    print("   - 用户可轻松自定义配置")

if __name__ == "__main__":
    print("欢迎使用 Agent Theory 项目!")
    print("这个项目演示了AI Agent的核心概念和原理")
    print()
    
    print("请选择要运行的演示:")
    print("1. AI Agent核心概念演示 (LLM, Agent, Tools, Function Call, MCP)")
    print("2. 原始Agent示例")
    print("3. 面向对象架构演示")
    print("4. 高级面向对象架构演示")
    print("5. 运行全部演示")
    
    choice = input("请输入选择 (1/2/3/4/5): ").strip()
    
    if choice == "1":
        print("\n运行AI Agent核心概念演示...\n")
        run_core_concepts_demo()
    elif choice == "2":
        print("\n运行原始Agent示例...\n")
        # 检查API Key是否配置
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("警告: 未找到 OPENAI_API_KEY 环境变量")
            print("请在.env文件中设置您的 API Key")
        else:
            run_original_example()
    elif choice == "3":
        print("\n运行面向对象架构演示...\n")
        run_oop_demo()
    elif choice == "4":
        print("\n运行高级面向对象架构演示...\n")
        run_advanced_oop_demo()
    elif choice == "5":
        print("\n运行AI Agent核心概念演示...\n")
        run_core_concepts_demo()
        print("\n运行面向对象架构演示...\n")
        run_oop_demo()
        print("\n运行高级面向对象架构演示...\n")
        run_advanced_oop_demo()
        print("\n运行原始Agent示例...\n")
        # 检查API Key是否配置
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("警告: 未找到 OPENAI_API_KEY 环境变量")
            print("请在.env文件中设置您的 API Key")
        else:
            run_original_example()
    else:
        print("\n默认运行高级面向对象架构演示...\n")
        run_advanced_oop_demo()
    
    print()
    print("项目文件结构:")
    print("- model/simple_agent.py: SimpleAgent类的实现")
    print("- model/llm_decision_maker.py: LLM决策器实现")
    print("- examples/: 包含各种概念演示的目录")
    print("  - llm_example.py: LLM概念演示")
    print("  - agent_example.py: Agent概念演示")
    print("  - tools_example.py: Tools概念演示")
    print("  - function_call_example.py: Function Call概念演示")
    print("  - mcp_example.py: MCP概念演示")
    print("  - oop_demo.py: 面向对象架构演示")
    print("  - advanced_oop_demo.py: 高级面向对象架构演示")
    print("  - main_demo.py: 综合演示入口")
    print("- .env: 环境变量配置文件(包含API Key)")
    print("- requirements.txt: 项目依赖包列表")
    print("- README.md: 项目说明文档")
    print("- main.py: 项目入口点")