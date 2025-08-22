import pygame
import os
import time

def play_audio(audio_file, wait_for_completion=True):
    """
    播放音频文件
    
    :param audio_file: 音频文件路径
    :param wait_for_completion: 是否等待播放完成
    :return: 播放是否成功
    """
    try:
        # 初始化pygame音频
        pygame.mixer.init()
        
        # 检查文件是否存在
        if not os.path.exists(audio_file):
            print(f"❌ 音频文件不存在: {audio_file}")
            return False
        
        print(f"🔊 正在播放音频: {audio_file}")
        
        # 加载并播放音频
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.play()
        
        if wait_for_completion:
            # 等待播放完成
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)
            print("✅音频播放完成")
        else:
            print("▶️ 音频开始播放（非阻塞模式）")
        
        return True
        
    except Exception as e:
        print(f"❌ 播放音频时出错: {e}")
        return False
    
    finally:
        # 清理资源
        try:
            pygame.mixer.quit()
        except:
            pass

def play_audio_non_blocking(audio_file):
    """
    非阻塞方式播放音频（不等待播放完成）
    
    :param audio_file: 音频文件路径
    :return: 播放是否成功
    """
    return play_audio(audio_file, wait_for_completion=False)

def stop_audio():
    """
    停止当前播放的音频
    """
    try:
        pygame.mixer.music.stop()
        print("⏹️ 音频播放已停止")
    except:
        pass

if __name__ == "__main__":
    # 测试播放功能
    test_file = "response.mp3"
    if os.path.exists(test_file):
        print("测试播放功能...")
        play_audio(test_file)
    else:
        print(f"测试文件 {test_file} 不存在，请先运行 robot.py 生成语音文件")
