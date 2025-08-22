# MBTI人格机器人 🤖🎭

这是一个具有动态MBTI人格特征的智能语音机器人，每次运行时会随机选择一个MBTI人格类型，并在与大模型对话时保持该人格特征。

## 🌟 功能特点

- **🎭 动态MBTI人格**: 每次运行随机生成16种MBTI人格之一
- **🎤 语音交互**: 支持语音输入、识别、合成和播放
- **🤖 智能对话**: 集成本地大模型，保持人格一致性
- **📝 对话记录**: 自动保存对话历史和人格信息
- **🔔 唤醒词**: 支持自定义唤醒词，避免误触发

## 🏗️ 系统架构

```
robot.py (主程序)
├── voice/ (语音模块)
│   ├── func_recognize.py (语音识别)
│   ├── func_sythensize.py (语音合成)
│   └── func_player.py (语音播放)
├── model/ (模型模块)
│   ├── src.py (大模型接口)
│   ├── persona_manager.py (人格管理)
│   ├── prompts.json (MBTI类型定义)
│   └── persona.json (人格档案)
```

## 🚀 使用方法

### 1. 基本运行
```bash
python3 robot.py
```

### 2. 工作流程
1. **🎭 人格生成**: 随机选择一个MBTI人格
2. **🔔 等待唤醒**: 说出唤醒词开始对话
3. **🎤 语音输入**: 录制6秒语音问题
4. **🤖 智能回复**: 大模型根据MBTI人格特征回答
5. **🔊 语音播放**: 播放生成的语音回复

### 3. 唤醒词配置
在 `robot.py` 中修改 `WAKE_WORDS` 数组：
```python
WAKE_WORDS = ["小助手", "你好助手", "hey moss", "moss", "嗨莫斯", "嘿莫斯"]
```

## 🎭 MBTI人格类型

系统包含16种MBTI人格类型，每种都有独特的性格特点和表达风格：

- **ISTJ**: 务实、谨慎、守纪律
- **ISFJ**: 温和、细心、有责任感
- **ESTJ**: 果断、组织力强、喜欢掌控
- **ESFJ**: 热情、合群、乐于助人
- **INFJ**: 深思熟虑、富有理想
- **INFP**: 富有想象力、同理心强
- **ENFJ**: 善于沟通、关注他人情感
- **ENFP**: 创造力强、乐观开朗
- **INTJ**: 战略性强、善于规划
- **INTP**: 分析型思考者、富有好奇心
- **ENTJ**: 目标导向、果断自信
- **ENTP**: 机智、辩论高手
- **ISTP**: 冷静、动手能力强
- **ISFP**: 温柔、安静、注重感受
- **ESTP**: 大胆、爱冒险
- **ESFP**: 热情、爱玩、喜欢社交

## ⚙️ 配置说明

### 百度API配置
在 `voice/config.py` 中配置百度语音识别和合成API：
```python
BAIDU_API_KEY = "your_api_key"
BAIDU_SECRET_KEY = "your_secret_key"
```

### 大模型配置
在 `model/src.py` 中配置本地大模型服务地址：
```python
url = "http://localhost:8000/chat/"
```

## 📁 文件说明

- **`robot.py`**: 主程序，整合所有功能模块
- **`voice/func_recognize.py`**: 语音识别模块
- **`voice/func_sythensize.py`**: 语音合成模块
- **`voice/func_player.py`**: 语音播放模块
- **`model/src.py`**: 大模型接口模块
- **`model/persona_manager.py`**: MBTI人格管理模块
- **`model/prompts.json`**: MBTI人格类型定义
- **`model/persona.json`**: 当前人格档案（自动生成）

## 🔧 依赖安装

```bash
pip install pygame sounddevice numpy requests
```

## 🎯 使用场景

- **个性化助手**: 每次对话都有不同的性格特征
- **教育应用**: 模拟不同性格类型的导师
- **娱乐聊天**: 体验与不同人格类型的对话
- **研究测试**: MBTI人格理论的实际应用

## 📝 注意事项

1. 确保百度API服务正常运行
2. 确保本地大模型服务在8000端口运行
3. 每次运行会生成新的随机人格
4. 对话历史会自动保存到 `persona.json`
5. 语音文件会保存在项目根目录

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

---

**享受与不同MBTI人格的对话体验吧！** 🎉 