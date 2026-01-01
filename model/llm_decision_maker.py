# -*- coding: utf-8 -*-
import json
import os
from typing import Dict, Any, List, Optional
from dotenv import load_dotenv
from openai import OpenAI

# 加载环境变量
load_dotenv()

# *************************************************
# @Time         : 2026/1/1 23:00
# @Author       : xingxiaolin
# @Site         : 
# @File         : llm_api.py
# @Software     : PyCharm
# @Description  : 使用真实大语言模型API进行决策
# *************************************************


class LLMDecisionMaker:
    """
    使用真实大语言模型API进行决策的类
    这个类使用真实的大模型来分析用户输入和可用工具，决定调用哪个工具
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
        
        # 定义系统提示，指导模型如何选择工具
        self.system_prompt = """
        你是一个工具选择助手。根据用户的请求和可用的工具列表，选择最合适的工具并返回JSON格式的结果。
        返回格式必须是JSON字符串，包含action和action_input字段：
        {
            "action": "工具名称",
            "action_input": {
                "参数名": "参数值"
            }
        }
        
        如果没有合适的工具，action字段设为"None"。
        """
    
    def decide_tool(self, user_input: str, available_tools: List[str], tools_info: Dict[str, str] = None) -> Dict[str, Any]:
        """
        根据用户输入和可用工具，使用大模型决定调用哪个工具
        :param user_input: 用户输入的查询
        :param available_tools: 可用工具列表
        :param tools_info: 工具信息字典，包含工具描述
        :return: 包含工具名和参数的字典
        """
        if tools_info is None:
            tools_info = {}
        
        # 构建工具描述
        tools_description = "可用工具列表：\n"
        for tool_name in available_tools:
            description = tools_info.get(tool_name, "无描述")
            tools_description += f"- {tool_name}: {description}\n"
        
        # 构建用户消息
        user_message = f"{tools_description}\n用户请求：{user_input}"
        
        try:
            # 调用大模型API
            response = self.client.chat.completions.create(
                model=os.getenv("LLM_MODEL", "gpt-3.5-turbo"),  # 可以根据需要修改模型
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.1,  # 低温度以获得更确定性的输出
                max_tokens=200
            )
            
            # 解析模型响应
            response_text = response.choices[0].message.content.strip()
            
            # 尝试解析JSON响应
            try:
                result = json.loads(response_text)
                action = result.get("action")
                action_input = result.get("action_input", {})
                
                if action and action != "None":
                    return {
                        "tool_name": action,
                        "arguments": action_input
                    }
                else:
                    return {
                        "tool_name": None,
                        "arguments": {}
                    }
            except json.JSONDecodeError:
                # 如果JSON解析失败，尝试从文本中提取信息
                return {
                    "tool_name": None,
                    "arguments": {}
                }
                
        except Exception as e:
            print(f"调用大模型API时出错: {e}")
            return {
                "tool_name": None,
                "arguments": {}
            }
