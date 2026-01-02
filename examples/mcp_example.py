# -*- coding: utf-8 -*-
"""
MCP (Model Context Protocol) 示例
演示模型上下文协议的概念和功能
"""

import json
from typing import Dict, Any, List, Callable, Optional
from abc import ABC, abstractmethod
import datetime


class MCPResource(ABC):
    """
    MCP资源的抽象基类
    MCP资源是可以被AI模型通过标准协议访问的外部资源
    """
    
    @abstractmethod
    def get_name(self) -> str:
        """获取资源名称"""
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        """获取资源描述"""
        pass
    
    @abstractmethod
    def get_parameters_schema(self) -> Dict[str, Any]:
        """获取参数模式"""
        pass
    
    @abstractmethod
    def execute(self, **kwargs) -> Any:
        """执行资源操作"""
        pass


class FileResource(MCPResource):
    """文件资源示例"""
    
    def get_name(self) -> str:
        return "file_reader"
    
    def get_description(self) -> str:
        return "读取文件内容的资源"
    
    def get_parameters_schema(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "文件路径"
                }
            },
            "required": ["file_path"]
        }
    
    def execute(self, file_path: str) -> str:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                return f"文件内容 ({len(content)} 字符):\n{content[:200]}..." if len(content) > 200 else f"文件内容:\n{content}"
        except Exception as e:
            return f"读取文件错误: {e}"


class WeatherResource(MCPResource):
    """天气资源示例"""
    
    def get_name(self) -> str:
        return "weather_service"
    
    def get_description(self) -> str:
        return "获取天气信息的服务"
    
    def get_parameters_schema(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "城市名称"
                }
            },
            "required": ["city"]
        }
    
    def execute(self, city: str) -> str:
        # 模拟天气数据
        weather_data = {
            "北京": "晴天，温度 15°C，湿度 45%",
            "上海": "多云，温度 18°C，湿度 60%",
            "广州": "雨天，温度 22°C，湿度 80%"
        }
        return f"{city}的天气: {weather_data.get(city, '暂无数据')}"


class TimeResource(MCPResource):
    """时间资源示例"""
    
    def get_name(self) -> str:
        return "time_service"
    
    def get_description(self) -> str:
        return "获取当前时间的服务"
    
    def get_parameters_schema(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {},
            "required": []
        }
    
    def execute(self, **kwargs) -> str:
        return f"当前时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"


class MCPProtocol:
    """
    模型上下文协议实现
    提供标准化接口来管理外部资源
    """
    
    def __init__(self):
        self.resources: Dict[str, MCPResource] = {}
        self.history: List[Dict[str, Any]] = []
    
    def register_resource(self, resource: MCPResource):
        """注册MCP资源"""
        name = resource.get_name()
        self.resources[name] = resource
        print(f"MCP资源注册: {name} - {resource.get_description()}")
    
    def get_available_resources(self) -> List[Dict[str, Any]]:
        """获取可用资源列表（用于LLM理解）"""
        resources_info = []
        for name, resource in self.resources.items():
            resources_info.append({
                "name": name,
                "description": resource.get_description(),
                "parameters": resource.get_parameters_schema()
            })
        return resources_info
    
    def call_resource(self, resource_name: str, **kwargs) -> Any:
        """调用MCP资源"""
        if resource_name not in self.resources:
            return {"error": f"MCP资源 {resource_name} 不存在"}
        
        resource = self.resources[resource_name]
        
        try:
            result = resource.execute(**kwargs)
            
            # 记录调用历史
            self.history.append({
                "resource": resource_name,
                "arguments": kwargs,
                "result": result,
                "timestamp": datetime.datetime.now().isoformat()
            })
            
            return result
        except Exception as e:
            error_result = f"MCP资源调用错误: {e}"
            self.history.append({
                "resource": resource_name,
                "arguments": kwargs,
                "result": error_result,
                "timestamp": datetime.datetime.now().isoformat()
            })
            return error_result
    
    def get_history(self) -> List[Dict[str, Any]]:
        """获取调用历史"""
        return self.history


class MCPExample:
    """
    MCP示例类
    """
    
    def __init__(self):
        self.mcp = MCPProtocol()
    
    def demonstrate_mcp_concept(self):
        """
        演示MCP (Model Context Protocol) 的概念和功能
        """
        print("=== MCP (Model Context Protocol) 示例 ===")
        print("MCP (Model Context Protocol) 是一种标准化协议，用于扩展AI模型的能力：")
        print("- 定义模型与外部工具和服务的通信标准")
        print("- 提供一致的接口来集成各种工具")
        print("- 支持动态发现和注册可用工具")
        print("- 允许工具以标准化方式向模型提供信息")
        print("- 使模型能够通过统一接口访问不同类型的外部资源")
        print()
        
        # 注册MCP资源
        print("1. 注册MCP资源:")
        self.mcp.register_resource(FileResource())
        self.mcp.register_resource(WeatherResource())
        self.mcp.register_resource(TimeResource())
        print()
        
        # 显示可用资源
        print("2. 可用MCP资源（用于LLM理解）:")
        resources = self.mcp.get_available_resources()
        for resource in resources:
            print(f"  - {resource['name']}: {resource['description']}")
            print(f"    参数: {json.dumps(resource['parameters'], ensure_ascii=False, indent=4)}")
        print()
        
        # 演示MCP调用
        print("3. MCP资源调用演示:")
        
        # 调用时间资源
        print("调用时间服务:")
        time_result = self.mcp.call_resource("time_service")
        print(f"  结果: {time_result}")
        print()
        
        # 调用天气资源
        print("调用天气服务:")
        weather_result = self.mcp.call_resource("weather_service", city="北京")
        print(f"  结果: {weather_result}")
        print()
        
        # 模拟文件资源调用（使用当前目录的README.md）
        print("调用文件服务:")
        try:
            file_result = self.mcp.call_resource("file_reader", file_path="README.md")
            print(f"  结果: {file_result[:100]}...")  # 只显示前100个字符
        except:
            print("  结果: 文件不存在或无法读取")
        print()
        
        # 显示调用历史
        print("4. MCP调用历史:")
        history = self.mcp.get_history()
        for i, record in enumerate(history, 1):
            print(f"  {i}. {record['resource']}({record['arguments']}) at {record['timestamp'][:19]}")
            print(f"     结果: {str(record['result'])[:100]}...")
        print()
        
        print("MCP的核心优势:")
        print("- 标准化: 提供统一的接口协议")
        print("- 可扩展: 支持动态注册新资源")
        print("- 安全性: 通过协议层控制资源访问")
        print("- 互操作性: 不同系统可遵循相同协议")
        print("- 发现机制: 支持动态发现可用资源")


if __name__ == "__main__":
    mcp_example = MCPExample()
    mcp_example.demonstrate_mcp_concept()