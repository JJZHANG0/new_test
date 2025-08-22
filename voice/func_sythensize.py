# baidu_tts.py
from aip import AipSpeech
import urllib.parse

# ---------------------------
# 1. 配置你自己的百度智能云账号信息
# ---------------------------

APP_ID = "119812145"
API_KEY = "p9vdGZYrapwbhRNLVtBos2yi"
SECRET_KEY = "CQxpf1UWJlZEwKbUCfpgKryfbhtGU4hl"

client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)

def baidu_tts(text, out_file="output.mp3", vol=5, spd=5, pit=5, per=5118):
    """
    调用百度在线TTS接口，把文字合成语音保存为 MP3 文件
    :param text: 待合成文本（建议<=120字，长文本可自行分段）
    :param out_file: 输出文件名
    :param vol: 音量 [0-15] 默认5
    :param spd: 语速 [0-9] 默认5
    :param pit: 音调 [0-9] 默认5
    :param per: 发音人
                普通：0=度小美(女), 1=度小宇(男), 3=度逍遥, 4=度丫丫
                精品：5003=度逍遥精品, 5118=度小鹿, 106=度博文, 110=度小童,
                     111=度小萌, 103=度米朵, 5=度小娇
    """
    # 按官方要求再做一次 urlencode（SDK内部已做1次）
    safe_text = urllib.parse.quote_plus(text)

    # 调用合成接口
    result = client.synthesis(
        safe_text,  # 合成的文本
        lang='zh',  # 中文
        ctp=1,      # 客户端类型: 固定值
        options={
            "vol": vol,
            "spd": spd,
            "pit": pit,
            "per": per
        }
    )

    # 如果返回的是二进制音频数据
    if not isinstance(result, dict):
        with open(out_file, "wb") as f:
            f.write(result)
        print(f"✅ 已生成语音文件: {out_file}")
    else:
        # 出错时返回 dict，例如 {"err_no":500,"err_msg":"notsupport."}
        print("❌ 语音合成失败：", result)

if __name__ == "__main__":
    text = "请问处女座男生有什么特点', 'response': '处女座男生通常被认为具有以下一些特点：\n\n1. **追求完美**：他们往往对自己的工作和生活有极高的要求，力求做到最好。\n2. **注重细节**：对小事也能够细心留意，不会因为事情看似微小而忽略它们的重要性。\n3. **理性思维**：倾向于用理性和逻辑来分析问题，并作出决定。不太容易被情绪左右。\n4. **责任感强**：一旦承诺了某件事或某个人，他们会尽全力去履行自己的责任和义务。\n5. **勤奋努力**：工作上往往表现出极大的耐心和持久力，愿意为实现目标付出艰苦的努力。\n6. **注重秩序与条理**：他们的生活环境、工作区域等往往会保持整洁有序的状态。\n\n需要注意的是，以上描述是根据星座理论总结出的一般性特征，并不代表所有处女座男生都会完全符合这些特质。每个人的性格形成受到多种因素的影响，包括但不限于星座、家庭教育、个人经历等，因此具体到某一个人身上时可能会有较大的差异。"

    baidu_tts(text, out_file="hello.mp3", per=6567) # 6567
