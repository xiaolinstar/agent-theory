# -*- coding: utf-8 -*-
"""
Function Call 示例
演示LLM与工具交互的机制
"""

import json
from typing import Dict, Any, Callable


class FunctionCallExample:
    """
    演示Function Call功能的类
    Function Call是LLM与工具交互的机制，允许模型识别何时需要调用特定工具
    """
    
    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}
        self.call_history = []
    
    def register_tool(self, name: str, func: Callable, description: str, parameters: Dict[str, Any]):
        """
        注册工具，包含函数调用所需的信息
        """
        self.tools[name] = {
            "function": func,
            "description": description,
            "parameters": parameters
        }
    
    def get_tools_schema(self) -> list:
        """
        获取工具的JSON Schema格式，用于Function Call
        """
        schemas = []
        for name, tool_info in self.tools.items():
            schema = {
                "type": "function",
                "function": {
                    "name": name,
                    "description": tool_info["description"],
                    "parameters": tool_info["parameters"]
                }
            }
            schemas.append(schema)
        return schemas
    
    def simulate_llm_decision(self, user_input: str) -> Dict[str, Any]:
        """
        模拟LLM的Function Call决策过程
        """
        print(f"模拟LLM分析: '{user_input}'")
        
        # 根据用户输入决定调用哪个工具
        if "时间" in user_input or "date" in user_input.lower() or "now" in user_input.lower():
            return {
                "name": "get_current_time",
                "arguments": {}
            }
        elif "计算" in user_input or "compute" in user_input.lower() or "calculate" in user_input.lower():
            # 简单解析数学表达式
            import re
            numbers = re.findall(r'\d+', user_input)
            ops = re.findall(r'[+\-*/]', user_input)
            if numbers and ops:
                expression = f"{numbers[0]} {ops[0]} {numbers[1]}" if len(numbers) >= 2 and len(ops) >= 1 else "2 + 2"
                return {
                    "name": "calculate",
                    "arguments": {"expression": expression}
                }
        elif "天气" in user_input or "weather" in user_input.lower():
            # 提取城市名（简化处理）
            city = "北京"  # 默认城市
            if "上海" in user_input:
                city = "上海"
            elif "广州" in user_input:
                city = "广州"
            
            return {
                "name": "get_weather",
                "arguments": {"city": city}
            }
        elif "文件" in user_input or "list" in user_input.lower():
            return {
                "name": "list_files",
                "arguments": {"directory": "."}
            }
        
        # 默认返回简单响应
        return {
            "name": "simple_response",
            "arguments": {"message": user_input}
        }
    
    def execute_function_call(self, call_info: Dict[str, Any]) -> Any:
        """
        执行函数调用
        """
        tool_name = call_info["name"]
        arguments = call_info["arguments"]
        
        if tool_name not in self.tools:
            return {"error": f"工具 {tool_name} 不存在"}
        
        print(f"执行函数调用: {tool_name}({arguments})")
        
        try:
            result = self.tools[tool_name]["function"](**arguments)
            
            # 记录调用历史
            self.call_history.append({
                "function": tool_name,
                "arguments": arguments,
                "result": result
            })
            
            return result
        except Exception as e:
            error_result = f"函数调用错误: {e}"
            self.call_history.append({
                "function": tool_name,
                "arguments": arguments,
                "result": error_result
            })
            return error_result
    
    def demonstrate_function_call_concept(self):
        """
        演示Function Call的概念和功能
        """
        print("=== Function Call (函数调用) 示例 ===")
        print("Function Call是LLM与工具交互的机制，允许模型：")
        print("- 识别何时需要调用特定工具")
        print("- 确定调用工具所需的参数")
        print("- 生成结构化的调用指令")
        print("- 在调用完成后处理返回结果")
        print()
        
        # 注册工具
        print("1. 注册工具（定义可调用的函数）:")
        self.register_tool(
            "get_current_time",
            self.get_current_time,
            "获取当前时间",
            {
                "type": "object",
                "properties": {},
                "required": []
            }
        )
        
        self.register_tool(
            "calculate",
            self.calculate,
            "执行数学计算",
            {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "数学表达式"
                    }
                },
                "required": ["expression"]
            }
        )
        
        self.register_tool(
            "get_weather",
            self.get_weather,
            "获取指定城市的天气信息",
            {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称"
                    }
                },
                "required": ["city"]
            }
        )
        
        self.register_tool(
            "list_files",
            self.list_files,
            "列出目录中的文件",
            {
                "type": "object",
                "properties": {
                    "directory": {
                        "type": "string",
                        "description": "目录路径"
                    }
                },
                "required": ["directory"]
            }
        )
        
        self.register_tool(
            "simple_response",
            self.simple_response,
            "简单响应",
            {
                "type": "object",
                "properties": {
                    "message": {
                        "type": "string",
                        "description": "用户消息"
                    }
                },
                "required": ["message"]
            }
        )
        
        print(f"已注册 {len(self.tools)} 个工具")
        print()
        
        # 显示工具schema
        print("2. 工具Schema（用于LLM理解可用工具）:")
        tools_schema = self.get_tools_schema()
        for schema in tools_schema:
            print(f"  - {schema['function']['name']}: {schema['function']['description']}")
        print()
        
        # 演示Function Call过程
        print("3. Function Call 过程演示:")
        
        test_queries = [
            "现在几点了？",
            "计算 5 + 3 的结果",
            "北京的天气如何？",
            "列出当前目录的文件",
            "你好，世界！"
        ]
        
        for query in test_queries:
            print(f"\n用户输入: {query}")
            
            # 模拟LLM决策
            call_info = self.simulate_llm_decision(query)
            print(f"LLM决策: 调用 {call_info['name']} 工具，参数: {call_info['arguments']}")
            
            # 执行函数调用
            result = self.execute_function_call(call_info)
            print(f"函数调用结果: {result}")
        
        print()
        print("4. Function Call 调用历史:")
        for i, call in enumerate(self.call_history, 1):
            print(f"  {i}. {call['function']}({call['arguments']}) -> {call['result']}")
        
        print()
        print("Function Call的核心机制:")
        print("- 模型分析用户请求，识别需要外部工具协助的任务")
        print("- 模型生成结构化的工具调用指令")
        print("- 系统执行工具并返回结果")
        print("- 模型使用结果生成最终响应")
    
    def get_current_time(self) -> str:
        """获取当前时间"""
        import datetime
        return f"当前时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    
    def calculate(self, expression: str) -> str:
        """执行数学计算"""
        try:
            # 安全计算表达式（在实际应用中应使用更安全的方法）
            allowed_chars = set('0123456789+-*/(). ')
            if not all(c in allowed_chars for c in expression):
                return "错误: 表达式包含不允许的字符"
            
            result = eval(expression)
            return f"计算结果: {expression} = {result}"
        except Exception as e:
            return f"计算错误: {e}"
    
    def get_weather(self, city: str) -> str:
        """获取天气信息（模拟）"""
        # 模拟天气数据
        weather_data = {
            "北京": "晴天，温度 15°C",
            "上海": "多云，温度 18°C",
            "广州": "雨天，温度 22°C"
        }
        return f"{city}的天气: {weather_data.get(city, '未知天气')}"
    
    def list_files(self, directory: str) -> str:
        """列出文件（模拟）"""
        import os
        try:
            files = os.listdir(directory)
            return f"目录 '{directory}' 包含 {len(files)} 个项目: {', '.join(files[:5])}{'...' if len(files) > 5 else ''}"
        except Exception as e:
            return f"列出目录错误: {e}"
    
    def simple_response(self, message: str) -> str:
        """简单响应"""
        return f"收到消息: {message}"


if __name__ == "__main__":
    function_call_example = FunctionCallExample()
    function_call_example.demonstrate_function_call_concept()