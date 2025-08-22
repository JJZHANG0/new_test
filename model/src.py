import requests
import json

def test_chat(prompt, system_prompt=None, options=None):
    """
    调用本地大模型接口
    
    :param prompt: 用户输入
    :param system_prompt: 系统提示词（MBTI人格特征）
    :param options: 模型参数选项
    :return: 模型回复
    """
    url = "http://localhost:8000/chat/"
    
    # 默认参数
    if options is None:
        options = {"temperature": 0.7, "max_tokens": 200}
    
    # 构建请求数据
    data = {
        "prompt": prompt,
        "options": options
    }
    
    # 如果有系统提示词，将其融入到用户提示词中
    if system_prompt:
        enhanced_prompt = f"{system_prompt}\n\n用户问题：{prompt}\n\n请用符合你性格特征的方式回答："
        data["prompt"] = enhanced_prompt
        print(f"🎭 已融入MBTI人格特征到提示词中")
    
    try:
        response = requests.post(url, json=data, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        final_result = result.get("response", "抱歉，我没有得到有效的回复。")
        
        return final_result
        
    except requests.exceptions.RequestException as e:
        print(f"❌ 请求失败: {e}")
        return f"抱歉，连接大模型失败: {e}"
    except json.JSONDecodeError as e:
        print(f"❌ 解析响应失败: {e}")
        return "抱歉，解析大模型响应失败。"
    except Exception as e:
        print(f"❌ 未知错误: {e}")
        return f"抱歉，发生了未知错误: {e}"

# 测试 /health 接口
def test_health():
    url = "http://localhost:8000/health"
    try:
        response = requests.get(url, timeout=10)
        print("Health Check:", response.json())
        return True
    except Exception as e:
        print(f"Health Check Failed: {e}")
        return False
# 测试 /health 接口
def test_health():
    url = "http://localhost:8000/health"
    response = requests.get(url)
    print("Health Check:", response.json())

if __name__ == "__main__":
    test_chat()
    # test_health()