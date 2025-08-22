import sounddevice as sd
import numpy as np
import wave, base64, requests, subprocess
from .config import BAIDU_API_KEY, BAIDU_SECRET_KEY, BAIDU_ASR_URL

# 1) 获取百度 Access Token（鉴权）
def get_baidu_token():
    url = ("https://aip.baidubce.com/oauth/2.0/token"
           f"?grant_type=client_credentials&client_id={BAIDU_API_KEY}&client_secret={BAIDU_SECRET_KEY}")
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return r.json().get("access_token")

# 2) 录音（直接录到 16kHz，避免二次转换；）
def record_wav_16k(out_wav="recorded.wav", seconds=6, device=None):
    RATE, CH, WIDTH = 16000, 1, 2  # 16kHz, 单声道, 16bit
    if device is not None:
        sd.default.device = device  # 你的麦克风编号，可省略
    print(f"🎤 录音 {seconds}s @ {RATE}Hz ...")
    audio = sd.rec(int(seconds * RATE), samplerate=RATE, channels=CH, dtype=np.int16)
    sd.wait()
    with wave.open(out_wav, 'wb') as wf:
        wf.setnchannels(CH)
        wf.setsampwidth(WIDTH)  # 16bit = 2 bytes
        wf.setframerate(RATE)
        wf.writeframes(audio.tobytes())
    print("✅ 录音完成:", out_wav)
    return out_wav

# 3) 发送到百度识别
def speech_to_text(wav_path):
    token = get_baidu_token()
    with open(wav_path, "rb") as f:
        audio_bytes = f.read()
    payload = {
        "format": "wav",
        "rate": 16000,          # 采样率要与录音保持一致
        "channel": 1,
        "token": token,
        "cuid": "your-device-id",
        "speech": base64.b64encode(audio_bytes).decode("utf-8"),
        "len": len(audio_bytes),
        "dev_pid": 1537         # 普通话
    }
    r = requests.post(BAIDU_ASR_URL, headers={"Content-Type": "application/json"}, json=payload, timeout=15)
    data = r.json()
    if data.get("err_no") == 0:
        return data["result"][0].strip()
    return None



if __name__ == "__main__":
    wav = record_wav_16k(seconds=6)         # 录 3 秒
    text = speech_to_text(wav)              # 识别
    print("✅ 识别结果：", text)
