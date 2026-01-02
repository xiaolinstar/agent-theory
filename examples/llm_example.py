# -*- coding: utf-8 -*-
"""
LLM (Large Language Model) 示例
演示大语言模型作为AI Agent核心决策引擎的功能
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# 加载环境变量
load_dotenv()

class LLMExample:
    """
    演示LLM（大语言模型）功能的类
    """
    def __init__(self):
        # 从环境变量加载API配置
        api_key = os.getenv("OPENAI_API_KEY")
        base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
        
        if not api_key:
            raise ValueError("OPENAI_API_KEY环境变量未设置")
        
        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        
        # 定义系统提示，指导模型行为
        self.system_prompt = """
        你是一个智能助手，能够理解自然语言并进行逻辑推理。
        请分析用户的问题并提供清晰、准确的回答。
        对于需要执行特定操作的问题，请返回JSON格式的工具调用指令。
        """
    
    def chat_completion(self, user_input: str) -> str:
        """
        使用LLM进行对话补全
        :param user_input: 用户输入
        :return: LLM的响应
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_input}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            return f"LLM调用出错: {e}"
    
    def demonstrate_llm_capabilities(self):
        """
        演示LLM的主要能力
        """
        print("=== LLM (大语言模型) 示例 ===")
        print("LLM是AI Agent的核心决策引擎，具有以下能力：")
        print()
        
        # 示例1: 自然语言理解
        print("1. 自然语言理解:")
        user_query = "什么是人工智能？请用简单的话解释。"
        print(f"   用户输入: {user_query}")
        response = self.chat_completion(user_query)
        print(f"   LLM响应: {response}")
        print()
        
        # 示例2: 逻辑推理
        print("2. 逻辑推理:")
        reasoning_query = "如果今天是星期一，100天后是星期几？请逐步计算。"
        print(f"   用户输入: {reasoning_query}")
        response = self.chat_completion(reasoning_query)
        print(f"   LLM响应: {response}")
        print()
        
        # 示例3: 生成结构化输出
        print("3. 生成结构化输出:")
        structured_query = "请为一个天气查询工具生成JSON格式的调用指令，参数为城市'北京'。"
        print(f"   用户输入: {structured_query}")
        response = self.chat_completion(structured_query)
        print(f"   LLM响应: {response}")
        print()
        
        print("LLM作为AI Agent的核心，负责:")
        print("- 理解用户意图")
        print("- 进行逻辑推理和规划")
        print("- 生成结构化输出（如工具调用指令）")
        print("- 决策调用哪个工具以及如何调用")


if __name__ == "__main__":
    llm_example = LLMExample()
    llm_example.demonstrate_llm_capabilities()