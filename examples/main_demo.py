# -*- coding: utf-8 -*-
"""
AI Agent 核心概念综合演示
演示 LLM, Agent, Tools, Function Call, MCP 的综合应用
"""

import sys
import os
# 添加当前目录到模块搜索路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from llm_example import LLMExample
from agent_example import AgentExample
from tools_example import ToolsExample
from function_call_example import FunctionCallExample
from mcp_example import MCPExample


def main():
    print("=========================================")
    print("AI Agent 核心概念综合演示")
    print("演示 LLM, Agent, Tools, Function Call, MCP")
    print("=========================================")
    print()
    
    print("开始演示各个概念...")
    print()
    
    # LLM 演示
    try:
        print("1. LLM (大语言模型) 演示:")
        llm_example = LLMExample()
        llm_example.demonstrate_llm_capabilities()
        print("\n" + "="*50 + "\n")
    except Exception as e:
        print(f"LLM 演示出错: {e}")
        print("\n" + "="*50 + "\n")
    
    # Agent 演示
    try:
        print("2. Agent (智能代理) 演示:")
        agent_example = AgentExample()
        agent_example.demonstrate_agent_capabilities()
        print("\n" + "="*50 + "\n")
    except Exception as e:
        print(f"Agent 演示出错: {e}")
        print("\n" + "="*50 + "\n")
    
    # Tools 演示
    try:
        print("3. Tools (工具) 演示:")
        tools_example = ToolsExample()
        tools_example.demonstrate_tools_concept()
        print("\n" + "="*50 + "\n")
    except Exception as e:
        print(f"Tools 演示出错: {e}")
        print("\n" + "="*50 + "\n")
    
    # Function Call 演示
    try:
        print("4. Function Call (函数调用) 演示:")
        func_call_example = FunctionCallExample()
        func_call_example.demonstrate_function_call_concept()
        print("\n" + "="*50 + "\n")
    except Exception as e:
        print(f"Function Call 演示出错: {e}")
        print("\n" + "="*50 + "\n")
    
    # MCP 演示
    try:
        print("5. MCP (Model Context Protocol) 演示:")
        mcp_example = MCPExample()
        mcp_example.demonstrate_mcp_concept()
        print("\n" + "="*50 + "\n")
    except Exception as e:
        print(f"MCP 演示出错: {e}")
        print("\n" + "="*50 + "\n")
    
    print("所有演示完成！")
    print()
    print("总结:")
    print("- LLM: 大语言模型，负责理解、推理和决策")
    print("- Agent: 智能代理，协调用户请求和工具执行")
    print("- Tools: 工具，执行具体任务的功能模块")
    print("- Function Call: 函数调用机制，LLM与工具的交互方式")
    print("- MCP: 模型上下文协议，标准化的工具访问协议")


if __name__ == "__main__":
    main()