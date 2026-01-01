# -*- coding: utf-8 -*-
import os
import json
from typing import Dict, Any, Callable, List
import inspect


# *************************************************
# @Time         : 2026/1/1 21:56
# @Author       : xingxiaolin
# @Site         : 
# @File         : SimpleAgent.py
# @Software:    : PyCharm
# @Description  : A simple agent implementation with tool registration and dynamic function calling
# *************************************************

class SimpleAgent:
    """
    SimpleAgent类实现了一个基础的AI Agent，具有以下功能：
    1. 工具注册机制
    2. 动态函数调用
    3. 模拟大模型决策逻辑
    """
    def __init__(self):
        self.tools: Dict[str, Callable] = {}
        self.tool_descriptions: Dict[str, str] = {}

    def register_tool(self, name: str, func: Callable, description: str = ""):
        """
        注册工具到Agent中
        :param name: 工具名称
        :param func: 工具函数
        :param description: 工具描述
        """
        self.tools[name] = func
        self.tool_descriptions[name] = description

    def get_available_tools(self) -> List[str]:
        """
        获取所有可用工具列表
        :return: 工具名称列表
        """
        return list(self.tools.keys())

    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """
        执行指定的工具
        :param tool_name: 工具名称
        :param kwargs: 工具执行参数
        :return: 工具执行结果
        """
        if tool_name not in self.tools:
            raise ValueError(f"Tool {tool_name} not found")
        
        tool_func = self.tools[tool_name]
        
        # 检查函数参数并调用
        try:
            return tool_func(**kwargs)
        except TypeError as e:
            # 如果参数不匹配，尝试获取函数签名并调整参数
            sig = inspect.signature(tool_func)
            valid_params = {}
            for param_name, param in sig.parameters.items():
                if param_name in kwargs:
                    valid_params[param_name] = kwargs[param_name]
            return tool_func(**valid_params)

    def get_tool_description(self, tool_name: str) -> str:
        """
        获取工具描述
        :param tool_name: 工具名称
        :return: 工具描述
        """
        return self.tool_descriptions.get(tool_name, "")

    def get_all_tools_info(self) -> Dict[str, str]:
        """
        获取所有工具的信息
        :return: 包含工具名称和描述的字典
        """
        return self.tool_descriptions.copy()

    def get_tools_schema(self) -> List[Dict[str, Any]]:
        """
        获取工具的JSON Schema格式，用于大模型理解工具
        :return: 工具的JSON Schema列表
        """
        schemas = []
        for name, func in self.tools.items():
            sig = inspect.signature(func)
            properties = {}
            required = []
            
            for param_name, param in sig.parameters.items():
                # 默认所有参数都是必需的，除非有默认值
                if param.default is param.empty:
                    required.append(param_name)
                
                # 根据参数类型推断JSON Schema类型
                param_type = "string"  # 默认为字符串
                if param.annotation is not param.empty:
                    if param.annotation == int:
                        param_type = "integer"
                    elif param.annotation == float:
                        param_type = "number"
                    elif param.annotation == bool:
                        param_type = "boolean"
                    elif param.annotation == list:
                        param_type = "array"
                
                properties[param_name] = {
                    "type": param_type,
                    "description": f"Parameter {param_name} for tool {name}"
                }
            
            schema = {
                "type": "function",
                "function": {
                    "name": name,
                    "description": self.tool_descriptions.get(name, f"Tool {name}"),
                    "parameters": {
                        "type": "object",
                        "properties": properties,
                        "required": required
                    }
                }
            }
            schemas.append(schema)
        
        return schemas


def read_projects(directory: str) -> str:
    """
    示例工具：读取指定目录下的项目文件
    :param directory: 目录路径
    :return: 目录中文件的字符串表示
    """
    try:
        files = os.listdir(directory)
        return f"Directory {directory} contains: {', '.join(files)}"
    except Exception as e:
        return f"Error reading directory {directory}: {str(e)}"


def get_current_project_files() -> str:
    """
    获取当前项目目录下的所有文件
    :return: 文件列表字符串
    """
    try:
        current_dir = os.getcwd()
        files = os.listdir(current_dir)
        return f"Current project directory ({current_dir}) contains: {', '.join(files)}"
    except Exception as e:
        return f"Error reading current directory: {str(e)}"


def list_directory_files(directory: str = ".") -> Dict[str, Any]:
    """
    列出目录中的文件和子目录
    :param directory: 要列出的目录，默认为当前目录
    :return: 包含文件和目录信息的字典
    """
    try:
        entries = os.listdir(directory)
        files = []
        dirs = []
        
        for entry in entries:
            full_path = os.path.join(directory, entry)
            if os.path.isfile(full_path):
                files.append(entry)
            elif os.path.isdir(full_path):
                dirs.append(entry)
        
        return {
            "directory": os.path.abspath(directory),
            "files": files,
            "directories": dirs,
            "total_entries": len(entries)
        }
    except Exception as e:
        return {"error": str(e)}