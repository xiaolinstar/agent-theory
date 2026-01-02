# -*- coding: utf-8 -*-
"""
高级面向对象架构演示
展示完整的AI Agent系统架构
"""

import sys
import os
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional, Callable
from dataclasses import dataclass

# 添加当前目录到模块搜索路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from model.simple_agent import Agent, FileOperations
from model.llm_decision_maker import LLMDecisionMaker


@dataclass
class ToolCall:
    """
    工具调用数据类
    """
    name: str
    arguments: Dict[str, Any]


class BaseComponent(ABC):
    """
    所有组件的基类
    """
    
    @abstractmethod
    def get_info(self) -> Dict[str, Any]:
        """
        获取组件信息
        """
        pass


class ToolInterface(ABC):
    """
    工具接口
    """
    
    @abstractmethod
    def execute(self, **kwargs) -> Any:
        """
        执行工具
        """
        pass
    
    @abstractmethod
    def get_schema(self) -> Dict[str, Any]:
        """
        获取工具的JSON Schema
        """
        pass


class BaseAgent(BaseComponent):
    """
    基础Agent类
    """
    
    def __init__(self, name: str = "BaseAgent"):
        self.name = name
        self.tools: Dict[str, ToolInterface] = {}
    
    def register_tool(self, tool: ToolInterface, name: str):
        """
        注册工具
        """
        self.tools[name] = tool
    
    def get_info(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "tool_count": len(self.tools),
            "tool_names": list(self.tools.keys())
        }


class EnhancedAgent(BaseAgent):
    """
    增强版Agent类，继承自BaseAgent
    """
    
    def __init__(self, name: str = "EnhancedAgent"):
        super().__init__(name)
        self.history: List[Dict[str, Any]] = []
        self.agent = Agent()  # 使用模型中的Agent
    
    def register_tool(self, name: str, func: Callable, description: str = ""):
        """
        注册工具到内部Agent
        """
        self.agent.register_tool(name, func, description)
    
    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """
        执行工具
        """
        result = self.agent.execute_tool(tool_name, **kwargs)
        
        # 记录历史
        self.history.append({
            "tool_name": tool_name,
            "arguments": kwargs,
            "result": result,
            "timestamp": __import__('datetime').datetime.now().isoformat()
        })
        
        return result
    
    def get_available_tools(self) -> List[str]:
        """
        获取可用工具列表
        """
        return self.agent.get_available_tools()
    
    def get_info(self) -> Dict[str, Any]:
        base_info = super().get_info()
        base_info.update({
            "history_count": len(self.history),
            "available_tools": self.get_available_tools()
        })
        return base_info


class LLMInterface(ABC):
    """
    LLM接口
    """
    
    @abstractmethod
    def decide_tool(self, user_input: str, available_tools: List[str], tools_info: Dict[str, str]) -> Dict[str, Any]:
        """
        决定使用哪个工具
        """
        pass


class EnhancedLLMDecisionMaker(LLMInterface):
    """
    增强版LLM决策器
    """
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        try:
            self.llm_decision_maker = LLMDecisionMaker(api_key=api_key, base_url=base_url)
            self._use_real_llm = True
        except ValueError:
            print("LLM设置失败，将使用模拟模式")
            self._use_real_llm = False
    
    def decide_tool(self, user_input: str, available_tools: List[str], tools_info: Dict[str, str]) -> Dict[str, Any]:
        """
        决定使用哪个工具
        """
        if self._use_real_llm:
            try:
                return self.llm_decision_maker.decide_tool(user_input, available_tools, tools_info)
            except Exception as e:
                print(f"LLM决策失败: {e}，使用模拟决策")
        
        # 模拟决策
        return self._simulate_decision(user_input, available_tools)
    
    def _simulate_decision(self, user_input: str, available_tools: List[str]) -> Dict[str, Any]:
        """
        模拟决策
        """
        if any(keyword in user_input.lower() for keyword in ["file", "list", "项目", "文件"]):
            if "get_current_project_files" in available_tools:
                return {"tool_name": "get_current_project_files", "arguments": {}}
            elif "list_directory_files" in available_tools:
                return {"tool_name": "list_directory_files", "arguments": {"directory": "."}}
        elif any(keyword in user_input.lower() for keyword in ["read", "目录"]):
            if "read_projects" in available_tools:
                return {"tool_name": "read_projects", "arguments": {"directory": "."}}
        
        return {"tool_name": None, "arguments": {}}


class AIAgentSystem:
    """
    AI Agent系统类，整合所有组件
    """
    
    def __init__(self, name: str = "AIAgentSystem"):
        self.name = name
        self.agent = EnhancedAgent(f"{name}-Agent")
        self.llm = EnhancedLLMDecisionMaker()
        self._setup_default_tools()
    
    def _setup_default_tools(self):
        """
        设置默认工具
        """
        self.agent.register_tool(
            "get_current_project_files",
            FileOperations.get_current_project_files,
            "获取当前项目目录下的所有文件"
        )
        
        self.agent.register_tool(
            "list_directory_files",
            FileOperations.list_directory_files,
            "列出指定目录中的文件和子目录"
        )
        
        self.agent.register_tool(
            "read_projects",
            FileOperations.read_projects,
            "读取指定目录下的项目文件"
        )
    
    def process_request(self, user_input: str) -> Optional[Any]:
        """
        处理用户请求
        """
        print(f"处理请求: {user_input}")
        
        # 获取可用工具和工具信息
        available_tools = self.agent.get_available_tools()
        tools_info = {name: self.agent.agent.get_tool_description(name) for name in available_tools}
        
        # LLM决策
        decision = self.llm.decide_tool(user_input, available_tools, tools_info)
        print(f"决策结果: {decision}")
        
        if decision["tool_name"]:
            try:
                result = self.agent.execute_tool(decision["tool_name"], **decision["arguments"])
                print(f"工具执行结果: {result}")
                return result
            except Exception as e:
                print(f"工具执行错误: {e}")
                return None
        else:
            print("未找到合适的工具")
            return None
    
    def get_system_info(self) -> Dict[str, Any]:
        """
        获取系统信息
        """
        return {
            "name": self.name,
            "agent_info": self.agent.get_info(),
            "tool_count": len(self.agent.get_available_tools())
        }


class SystemMonitor:
    """
    系统监控器
    """
    
    def __init__(self, system: AIAgentSystem):
        self.system = system
    
    def print_system_status(self):
        """
        打印系统状态
        """
        info = self.system.get_system_info()
        print("=== 系统状态 ===")
        print(f"系统名称: {info['name']}")
        print(f"工具数量: {info['tool_count']}")
        print(f"可用工具: {info['agent_info']['available_tools']}")
        print(f"历史记录数: {info['agent_info']['history_count']}")
        print()
    
    def print_architecture_info(self):
        """
        打印架构信息
        """
        print("=== 面向对象架构信息 ===")
        print("1. 继承体系:")
        print("   - BaseComponent (抽象基类)")
        print("   - BaseAgent -> EnhancedAgent")
        print("   - ToolInterface (工具接口)")
        print("   - LLMInterface (LLM接口)")
        print()
        print("2. 组合关系:")
        print("   - AIAgentSystem 组合了 EnhancedAgent 和 EnhancedLLMDecisionMaker")
        print("   - EnhancedAgent 使用了内部的 Agent 实例")
        print()
        print("3. 封装性:")
        print("   - 工具注册和执行被封装在 EnhancedAgent 中")
        print("   - LLM决策逻辑被封装在 EnhancedLLMDecisionMaker 中")
        print()
        print("4. 多态性:")
        print("   - 不同的LLM实现可以通过LLMInterface接口")
        print("   - 不同的工具实现可以通过ToolInterface接口")


def main():
    """
    主函数
    """
    print("=== 高级面向对象架构演示 ===")
    print("展示优化后的AI Agent系统架构")
    print()
    
    # 创建系统
    system = AIAgentSystem("DemoSystem")
    
    # 创建监控器
    monitor = SystemMonitor(system)
    
    # 显示系统状态
    monitor.print_system_status()
    
    # 显示架构信息
    monitor.print_architecture_info()
    
    # 测试请求处理
    test_queries = [
        "显示当前项目的所有文件",
        "列出当前目录的文件",
        "读取当前目录的项目"
    ]
    
    print("=== 请求处理演示 ===")
    for query in test_queries:
        print()
        system.process_request(query)
    
    print()
    print("=== 最终系统状态 ===")
    monitor.print_system_status()
    
    print("架构优化总结:")
    print("1. 清晰的继承体系 - 便于扩展和维护")
    print("2. 接口抽象 - 支持多态和替换")
    print("3. 职责分离 - 每个类有明确的职责")
    print("4. 组合优于继承 - 灵活的系统组装")
    print("5. 封装性良好 - 内部实现对外部透明")


if __name__ == "__main__":
    main()