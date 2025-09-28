import json
import os
import urllib.request
import urllib.error
from typing import Dict


def summary(input_data: Dict) -> str:
    """
    使用OpenAI生成数据摘要，返回可安全嵌入JSON的字符串

    Args:
        input_data: 输入数据字典

    Returns:
        str: 摘要文本，已进行JSON转义处理
    """
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-nano")
    if not api_key:
        error_msg = "未找到OPENAI_API_KEY环境变量"
        return json.dumps(error_msg, ensure_ascii=False)[1:-1]

    # 将输入数据转换为字符串用于提示
    data_str = json.dumps(input_data, ensure_ascii=False, indent=2)

    # 构建请求数据
    request_data = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "你是一个专业的数据分析师。请为给定的数据生成简洁而有用的摘要。摘要应该突出关键信息和模式。不超过50个字。",
            },
            {"role": "user", "content": f"请为以下数据生成摘要：\n\n{data_str}"},
        ],
        "max_tokens": 200,
        "temperature": 0.7,
    }

    try:
        # 转换为JSON字符串
        json_data = json.dumps(request_data, ensure_ascii=False).encode("utf-8")

        # 创建请求
        request = urllib.request.Request(
            url=f"{base_url}/chat/completions",
            data=json_data,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            },
            method="POST",
        )

        # 发送请求
        with urllib.request.urlopen(request) as response:
            response_data = json.loads(response.read().decode("utf-8"))

        # 提取摘要文本
        if "choices" in response_data and response_data["choices"]:
            summary_text = response_data["choices"][0]["message"]["content"]
            return summary_text
        else:
            error_msg = "API响应格式异常"
            return json.dumps(error_msg, ensure_ascii=False)[1:-1]

    except urllib.error.HTTPError as e:
        error_msg = f"HTTP错误: {e.code} - {e.reason}"
        return json.dumps(error_msg, ensure_ascii=False)[1:-1]
    except Exception as e:
        error_msg = f"生成摘要时出错: {str(e)}"
        return json.dumps(error_msg, ensure_ascii=False)[1:-1]
