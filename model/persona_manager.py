#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import random
import time
import uuid
from datetime import datetime
from pathlib import Path

class PersonaManager:
    """MBTI人格管理器"""
    
    def __init__(self, prompts_file="model/prompts.json", persona_file="model/persona.json"):
        self.prompts_file = Path(prompts_file)
        self.persona_file = Path(persona_file)
        self.prompts_data = {}
        self.persona_data = {}
        self.current_mbti = None
        
        # 加载数据
        self._load_data()
    
    def _load_data(self):
        """加载prompts和persona数据"""
        try:
            # 加载MBTI类型数据
            with open(self.prompts_file, 'r', encoding='utf-8') as f:
                self.prompts_data = json.load(f)
            # 加载或创建persona数据
            if self.persona_file.exists():
                with open(self.persona_file, 'r', encoding='utf-8') as f:
                    self.persona_data = json.load(f)
            else:
                self._create_default_persona()
        except Exception as e:
            print(f"加载数据失败: {e}")
            self._create_default_persona()
    
    def _create_default_persona(self):
        """创建默认persona结构"""
        self.persona_data = {
            "current_mbti": None,
            "personality_data": {
                "mbti_type": None,
                "traits": None,
                "style": None,
                "generated_at": None,
                "session_id": None
            },
            "conversation_context": {
                "user_name": None,
                "conversation_history": [],
                "preferences": {},
                "mood": "neutral"
            },
            "system_prompt_template": "你是一个具有{MBTI}人格特征的AI助手。你的性格特点是：{traits}。你的表达风格是：{style}。请始终保持这种人格特征，用符合你性格的方式回答用户的问题。记住：你是{MBTI}类型的人，不是普通的AI助手。"
        }
    
    def generate_random_persona(self):
        """随机生成一个MBTI人格"""
        if not self.prompts_data:
            print("没有可用的MBTI数据")
            return None
        
        # 随机选择一个MBTI类型
        mbti_type = random.choice(list(self.prompts_data.keys()))
        mbti_info = self.prompts_data[mbti_type]
        
        # 生成session ID
        session_id = str(uuid.uuid4())[:8]
        
        # 更新persona数据
        self.current_mbti = mbti_type
        self.persona_data["current_mbti"] = mbti_type
        self.persona_data["personality_data"].update({
            "mbti_type": mbti_type,
            "traits": mbti_info["traits"],
            "style": mbti_info["style"],
            "generated_at": datetime.now().isoformat(),
            "session_id": session_id
        })
        
        # 保存到文件
        self._save_persona()
        
        print(f"   已生成新的MBTI人格: {mbti_type}")
        print(f"   性格特点: {mbti_info['traits']}")
        print(f"   表达风格: {mbti_info['style']}")
        print(f"   会话ID: {session_id}")
        
        return mbti_type
    
    def get_current_persona(self):
        """获取当前人格信息"""
        if not self.current_mbti:
            return None
        
        return {
            "mbti_type": self.current_mbti,
            "traits": self.persona_data["personality_data"]["traits"],
            "style": self.persona_data["personality_data"]["style"],
            "session_id": self.persona_data["personality_data"]["session_id"]
        }
    
    def get_system_prompt(self):
        """获取格式化的系统提示词"""
        if not self.current_mbti:
            return None
        
        template = self.persona_data["system_prompt_template"]

        return template.format(
            MBTI=self.current_mbti,
            traits=self.persona_data["personality_data"]["traits"],
            style=self.persona_data["personality_data"]["style"]
        )
    
    def add_conversation_history(self, user_input, assistant_response):
        """添加对话历史"""
        timestamp = datetime.now().isoformat()
        conversation_entry = {
            "timestamp": timestamp,
            "user": user_input,
            "assistant": assistant_response,
            "mbti_type": self.current_mbti
        }
        
        self.persona_data["conversation_context"]["conversation_history"].append(conversation_entry)
        
        # 保持最近50条对话记录
        if len(self.persona_data["conversation_context"]["conversation_history"]) > 50:
            self.persona_data["conversation_context"]["conversation_history"] = \
                self.persona_data["conversation_context"]["conversation_history"][-50:]
        
        self._save_persona()
    
    def _save_persona(self):
        """保存persona数据到文件"""
        try:
            with open(self.persona_file, 'w', encoding='utf-8') as f:
                json.dump(self.persona_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存persona失败: {e}")
    
    def reset_persona(self):
        """重置人格（重新生成）"""
        print("重置人格...")
        self.generate_random_persona()
    
    def get_persona_summary(self):
        """获取人格摘要"""
        if not self.current_mbti:
            return "未设置人格"
        
        return f"当前人格: {self.current_mbti}\n特点: {self.persona_data['personality_data']['traits']}\n风格: {self.persona_data['personality_data']['style']}"

if __name__ == "__main__":
    # 测试人格管理器
    manager = PersonaManager()
    
    # 生成随机人格
    mbti = manager.generate_random_persona()
    # 获取系统提示词
    system_prompt = manager.get_system_prompt()
    print(f"\n系统提示词:\n{system_prompt}")
    
    # 显示人格摘要
    print(f"\n人格摘要:\n{manager.get_persona_summary()}")




