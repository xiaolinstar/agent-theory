# -*- coding: utf-8 -*-
"""
Tools 示例
演示AI Agent中工具的概念和功能
"""

from typing import Dict, Any, Callable
import os
import requests
import datetime


class ToolsExample:
    """
    演示Tools功能的类
    Tools是Agent可以调用的具体功能模块，执行实际任务
    """
    
    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}
    
    def register_tool(self, name: str, func: Callable, description: str, parameters: Dict[str, Any] = None):
        """
        注册工具
        :param name: 工具名称
        :param func: 工具函数
        :param description: 工具描述
        :param parameters: 工具参数定义
        """
        if parameters is None:
            parameters = {"type": "object", "properties": {}, "required": []}
        
        self.tools[name] = {
            "function": func,
            "description": description,
            "parameters": parameters
        }
        print(f"已注册工具: {name}")
        print(f"  描述: {description}")
        print(f"  参数: {parameters}")
        print()
    
    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """
        执行工具
        """
        if tool_name not in self.tools:
            raise ValueError(f"工具 {tool_name} 不存在")
        
        tool_func = self.tools[tool_name]["function"]
        try:
            return tool_func(**kwargs)
        except Exception as e:
            return f"工具执行错误: {e}"
    
    def demonstrate_tools_concept(self):
        """
        演示Tools的概念和功能
        """
        print("=== Tools (工具) 示例 ===")
        print("Tools是Agent可以调用的具体功能模块，它们执行实际任务，具有以下特点：")
        print("- 提供特定功能（如文件操作、网络请求、计算等）")
        print("- 通过统一接口注册到Agent中")
        print("- 可以是本地函数、API接口或外部服务")
        print("- 具有明确的输入参数和输出格式")
        print()
        
        # 注册各种类型的工具
        print("1. 本地函数工具:")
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
            "calculate_math",
            self.calculate_math,
            "执行数学计算",
            {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "数学表达式，如 '2 + 3 * 4'"
                    }
                },
                "required": ["expression"]
            }
        )
        
        print("2. 文件操作工具:")
        self.register_tool(
            "read_file",
            self.read_file,
            "读取文件内容",
            {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "文件路径"
                    }
                },
                "required": ["file_path"]
            }
        )
        
        self.register_tool(
            "list_directory",
            self.list_directory,
            "列出目录中的文件",
            {
                "type": "object",
                "properties": {
                    "directory_path": {
                        "type": "string",
                        "description": "目录路径，默认为当前目录"
                    }
                },
                "required": []
            }
        )
        
        print("3. 网络请求工具:")
        self.register_tool(
            "simple_web_request",
            self.simple_web_request,
            "发送简单的HTTP GET请求",
            {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "请求的URL"
                    }
                },
                "required": ["url"]
            }
        )
        
        print("4. 工具执行演示:")
        
        # 执行时间工具
        print("执行时间工具:")
        result = self.execute_tool("get_current_time")
        print(f"  结果: {result}")
        print()
        
        # 执行计算工具
        print("执行计算工具:")
        result = self.execute_tool("calculate_math", expression="2 + 3 * 4")
        print(f"  结果: {result}")
        print()
        
        # 执行文件工具
        print("执行文件工具:")
        result = self.execute_tool("list_directory")
        print(f"  结果: {result}")
        print()
        
        print("Tools的核心特征:")
        print("- 专门化: 每个工具专注于特定功能")
        print("- 标准化: 通过统一接口进行注册和调用")
        print("- 可扩展: 可以随时添加新工具")
        print("- 明确的输入输出: 有清晰的参数和返回格式")
    
    def get_current_time(self) -> str:
        """获取当前时间"""
        return f"当前时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    
    def calculate_math(self, expression: str) -> str:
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
    
    def read_file(self, file_path: str) -> str:
        """读取文件内容"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                return f"文件内容 ({len(content)} 字符):\n{content[:200]}..." if len(content) > 200 else f"文件内容:\n{content}"
        except Exception as e:
            return f"读取文件错误: {e}"
    
    def list_directory(self, directory_path: str = ".") -> str:
        """列出目录中的文件"""
        try:
            files = os.listdir(directory_path)
            return f"目录 '{directory_path}' 包含 {len(files)} 个项目: {', '.join(files[:10])}{'...' if len(files) > 10 else ''}"
        except Exception as e:
            return f"列出目录错误: {e}"
    
    def simple_web_request(self, url: str) -> str:
        """发送简单的HTTP GET请求"""
        try:
            response = requests.get(url, timeout=5)
            return f"HTTP {response.status_code}: {len(response.content)} 字节响应"
        except Exception as e:
            return f"网络请求错误: {e}"


if __name__ == "__main__":
    tools_example = ToolsExample()
    tools_example.demonstrate_tools_concept()