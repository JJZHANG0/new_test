#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# 第一步： 导入所需要的 功能
import time

import voice.func_recognize
import model.src
import voice.func_sythensize
import voice.func_player
import model.persona_manager

# ===== 唤醒词配置（可自行增删）=====
WAKE_WORDS = ["小助手", "你好助手", "hey moss", "moss", "嗨莫斯", "嘿莫斯"]

def _normalize(s: str) -> str:
    """简单归一化：小写、去空格与常见标点"""
    if not s:
        return ""
    s = s.lower()
    for ch in " ，。、：；？！,.!?;:":
        s = s.replace(ch, "")
    return s.replace(" ", "")

def _contains_wake(text: str) -> bool:
    """是否包含任一唤醒词"""
    t = _normalize(text)
    if not t:
        return False
    for w in WAKE_WORDS:
        if _normalize(w) in t:
            return True
    return False

def wait_for_wake():
    """循环短录音，直到听到唤醒词"""
    print("🔔 说出唤醒词后开始对话：", " / ".join(WAKE_WORDS))
    while True:
        # 短录音，低开销；你也可以改成 1.5~2.0 秒
        wav = voice.func_recognize.record_wav_16k(seconds=2)
        txt = voice.func_recognize.speech_to_text(wav) or ""
        if txt:
            print(f"[WakeCheck] {txt}")
        if _contains_wake(txt):
            print("✅ 唤醒成功！开始录制你的问题…")
            # 稍等半秒，避免唤醒尾音被下一段录音切入
            time.sleep(0.5)
            return
        # 未唤醒则继续监听（不额外打印，避免刷屏）

# ====== 主流程 ======
if __name__ == "__main__":
    # 初始化MBTI人格管理器
    print("正在初始化MBTI人格系统...")
    persona_manager = model.persona_manager.PersonaManager()
    
    # 生成随机MBTI人格
    current_mbti = persona_manager.generate_random_persona()
    if not current_mbti:
        print("人格生成失败，使用默认模式")
    
    # 获取系统提示词
    system_prompt = persona_manager.get_system_prompt()
    print(system_prompt)
    print(f"当前人格: {current_mbti}")
    print(f"人格特征: {persona_manager.get_current_persona()['traits']}")
    
    # A. 等待唤醒
    wait_for_wake()

    # B. 调用 录音和语音识别功能（保持你的原逻辑：录 6 秒正式问题）
    wav = voice.func_recognize.record_wav_16k(seconds=6)
    recognize_result = voice.func_recognize.speech_to_text(wav) or ""
    print(f"[User] {recognize_result}")

    # C. 调用 本地大模型（携带MBTI人格特征）
    print(f"\n正在调用大模型（{current_mbti}人格）...")
    model_result = model.src.test_chat(
        prompt=recognize_result, 
        system_prompt=system_prompt
    )
    print(f"[Assistant] {model_result}")
    
    # 记录对话历史
    persona_manager.add_conversation_history(recognize_result, model_result)

    # D. 做语音合成
    voice.func_sythensize.baidu_tts(model_result, out_file="response.mp3", per=6567)

    # E. 做语音播放
    print("\n🎵 开始播放语音回复...")
    voice.func_player.play_audio("response.mp3")
    
    # 显示会话总结
    print(f"\n 本次会话总结:")
    print(f"   人格类型: {current_mbti}")
    print(f"   用户输入: {recognize_result}")
    print(f"   助手回复: {model_result[:100]}...")
