# -*- coding: utf-8 -*-
"""
面向对象架构演示
展示优化后的AI Agent架构
"""

import sys
import os
# 添加当前目录到模块搜索路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from model.simple_agent import Agent, FileOperations
from model.llm_decision_maker import LLMDecisionMaker


class AIAgentSystem:
    """
    AI Agent系统类，整合所有组件
    """
    
    def __init__(self):
        self.agent = Agent()
        self.llm_decision_maker = None
        self._setup_tools()
    
    def _setup_tools(self):
        """
        设置工具
        """
        # 注册文件操作工具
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
        
        print("已注册工具:")
        for tool_name in self.agent.get_available_tools():
            print(f"  - {tool_name}: {self.agent.get_tool_description(tool_name)}")
    
    def setup_llm(self, api_key: str = None, base_url: str = None):
        """
        设置LLM决策器
        """
        try:
            self.llm_decision_maker = LLMDecisionMaker(api_key=api_key, base_url=base_url)
            print("LLM决策器已设置")
        except ValueError as e:
            print(f"LLM设置失败: {e}")
            print("将使用模拟模式")
    
    def process_request(self, user_input: str):
        """
        处理用户请求
        """
        print(f"\n用户输入: {user_input}")
        
        if self.llm_decision_maker:
            # 使用LLM进行决策
            decision = self.llm_decision_maker.decide_tool(
                user_input, 
                self.agent.get_available_tools(), 
                self.agent.get_all_tools_info()
            )
            print(f"LLM决策: {decision}")
        else:
            # 模拟决策
            decision = self._simulate_decision(user_input)
            print(f"模拟决策: {decision}")
        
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
    
    def _simulate_decision(self, user_input: str):
        """
        模拟LLM决策（在没有API密钥时使用）
        """
        if "文件" in user_input or "list" in user_input.lower():
            return {"tool_name": "get_current_project_files", "arguments": {}}
        elif "目录" in user_input:
            return {"tool_name": "list_directory_files", "arguments": {"directory": "."}}
        else:
            return {"tool_name": "get_current_project_files", "arguments": {}}


class DemoRunner:
    """
    演示运行器类
    """
    
    def __init__(self):
        self.system = AIAgentSystem()
    
    def run_demo(self):
        """
        运行演示
        """
        print("=== AI Agent 面向对象架构演示 ===")
        print("展示优化后的架构设计")
        print()
        
        # 设置LLM（可能失败，如果API密钥未设置）
        self.system.setup_llm()
        print()
        
        # 演示请求处理
        test_queries = [
            "显示当前项目的所有文件",
            "列出当前目录的文件",
            "读取当前目录的项目"
        ]
        
        for query in test_queries:
            self.system.process_request(query)
        
        print()
        print("=== 架构优势 ===")
        print("1. 模块化设计: 工具、LLM、Agent各组件职责清晰")
        print("2. 易于扩展: 可以轻松添加新工具和功能")
        print("3. 面向对象: 封装性好，代码可维护性强")
        print("4. 灵活性: 支持不同的LLM后端")
        print("5. 可测试性: 各组件可以独立测试")


def main():
    """
    主函数
    """
    demo = DemoRunner()
    demo.run_demo()


if __name__ == "__main__":
    main()