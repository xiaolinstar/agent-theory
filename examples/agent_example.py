# -*- coding: utf-8 -*-
"""
Agent 示例
演示AI Agent作为用户和工具之间的桥梁功能
"""

from typing import Dict, Any, Callable
import inspect
import json


class AgentExample:
    """
    演示Agent功能的类
    Agent是连接用户和工具的桥梁，负责协调和执行任务
    """
    
    def __init__(self):
        self.tools: Dict[str, Callable] = {}
        self.tool_descriptions: Dict[str, str] = {}
        self.conversation_history = []
    
    def register_tool(self, name: str, func: Callable, description: str = ""):
        """
        注册工具到Agent中
        :param name: 工具名称
        :param func: 工具函数
        :param description: 工具描述
        """
        self.tools[name] = func
        self.tool_descriptions[name] = description
        print(f"已注册工具: {name} - {description}")
    
    def get_available_tools(self) -> list:
        """
        获取可用工具列表
        """
        return list(self.tools.keys())
    
    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """
        执行指定工具
        :param tool_name: 工具名称
        :param kwargs: 工具参数
        :return: 工具执行结果
        """
        if tool_name not in self.tools:
            raise ValueError(f"工具 {tool_name} 不存在")
        
        tool_func = self.tools[tool_name]
        
        # 检查并调整参数
        try:
            return tool_func(**kwargs)
        except TypeError as e:
            sig = inspect.signature(tool_func)
            valid_params = {}
            for param_name, param in sig.parameters.items():
                if param_name in kwargs:
                    valid_params[param_name] = kwargs[param_name]
            return tool_func(**valid_params)
    
    def process_request(self, user_request: str, tool_decision: Dict[str, Any] = None):
        """
        处理用户请求
        :param user_request: 用户请求
        :param tool_decision: 工具调用决策（模拟LLM的输出）
        """
        print(f"\n用户请求: {user_request}")
        
        # 如果没有提供工具决策，则模拟一个
        if not tool_decision:
            # 模拟LLM的决策
            if "时间" in user_request or "date" in user_request.lower():
                tool_decision = {"name": "get_current_time", "arguments": {}}
            elif "文件" in user_request or "list" in user_request.lower():
                tool_decision = {"name": "list_project_files", "arguments": {}}
            else:
                tool_decision = {"name": "simple_response", "arguments": {"text": user_request}}
        
        print(f"决策调用工具: {tool_decision['name']}")
        print(f"工具参数: {tool_decision['arguments']}")
        
        # 执行工具
        try:
            result = self.execute_tool(tool_decision["name"], **tool_decision["arguments"])
            print(f"工具执行结果: {result}")
            
            # 将交互添加到会话历史
            self.conversation_history.append({
                "request": user_request,
                "tool_call": tool_decision,
                "result": result
            })
            
            return result
        except Exception as e:
            error_msg = f"工具执行错误: {e}"
            print(error_msg)
            return error_msg
    
    def get_conversation_history(self):
        """
        获取会话历史
        """
        return self.conversation_history
    
    def demonstrate_agent_capabilities(self):
        """
        演示Agent的主要能力
        """
        print("=== Agent (智能代理) 示例 ===")
        print("Agent是连接用户和工具的桥梁，负责协调和执行任务，主要职责包括：")
        print()
        
        # 注册一些示例工具
        print("1. 注册工具到Agent:")
        self.register_tool("get_current_time", self.get_current_time, "获取当前时间")
        self.register_tool("list_project_files", self.list_project_files, "列出项目文件")
        self.register_tool("simple_response", self.simple_response, "简单响应工具")
        print()
        
        # 示例1: 接收并解析用户请求
        print("2. 接收并解析用户请求:")
        self.process_request("现在几点了？")
        print()
        
        # 示例2: 调度和执行工具
        print("3. 调度和执行相应的工具:")
        self.process_request("列出项目中的所有文件")
        print()
        
        # 示例3: 整合结果并返回
        print("4. 整合工具执行结果并返回给用户:")
        self.process_request("你好，世界！")
        print()
        
        # 示例4: 维护会话状态
        print("5. 维护会话状态和上下文:")
        print("当前会话历史:")
        for i, interaction in enumerate(self.conversation_history, 1):
            print(f"   {i}. 请求: {interaction['request']}")
            print(f"      工具调用: {interaction['tool_call']['name']}")
            print(f"      结果: {interaction['result']}")
        print()
        
        print("Agent的核心职责:")
        print("- 接收并解析用户请求")
        print("- 与LLM交互，获取执行决策")
        print("- 调度和执行相应的工具")
        print("- 整合工具执行结果并返回给用户")
        print("- 维护会话状态和上下文")
    
    def get_current_time(self) -> str:
        """
        获取当前时间的工具
        """
        import datetime
        return f"当前时间是: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    
    def list_project_files(self) -> str:
        """
        列出项目文件的工具
        """
        import os
        try:
            files = os.listdir(".")
            return f"项目文件: {', '.join(files)}"
        except Exception as e:
            return f"列出文件时出错: {e}"
    
    def simple_response(self, text: str) -> str:
        """
        简单响应工具
        """
        return f"收到您的消息: {text}"


if __name__ == "__main__":
    agent_example = AgentExample()
    agent_example.demonstrate_agent_capabilities()