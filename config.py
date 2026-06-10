import os
from dotenv import load_dotenv

load_dotenv()


DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")
DASHSCOPE_BASE_URL = os.getenv(
    "DASHSCOPE_BASE_URL",
    "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
)
MODEL_NAME = os.getenv("MODEL_NAME", "qwen-plus")