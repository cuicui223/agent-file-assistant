import requests

from config import DASHSCOPE_API_KEY, DASHSCOPE_BASE_URL, MODEL_NAME
from tools.BaseTool import BaseTool


class LLMTool(BaseTool):
    """
    大模型工具：总结文本
    """

    name = "llm_tool"
    description = "用于总结文本内容"

    def summarize(self, text: str) -> str:
        if not DASHSCOPE_API_KEY:
            return "未配置 DASHSCOPE_API_KEY，跳过大模型总结。"

        headers = {
            "Authorization": f"Bearer {DASHSCOPE_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "system",
                    "content": "你是一个文件分析助手，请用简洁中文总结用户提供的文本。"
                },
                {
                    "role": "user",
                    "content": text[:3000]
                }
            ],
            "temperature": 0.3
        }

        try:
            response = requests.post(
                DASHSCOPE_BASE_URL,
                headers=headers,
                json=payload,
                timeout=30
            )

            response.raise_for_status()
            result = response.json()

            return result["choices"][0]["message"]["content"]

        except Exception as e:
            return f"调用大模型失败: {e}"

    def run(self, input_text: str) -> str:
        return self.summarize(input_text)