import os
from dotenv import load_dotenv
from openai import OpenAI # <-- We now import from openai

print("--- DeepSeek 线路测试开始 (v2) ---")

try:
    print("正在加载 .env 文件...")
    load_dotenv()
    print(".env 文件加载成功。")

    api_key = os.getenv("DEEPSEEK_API_KEY")

    if not api_key:
        print("错误：在 .env 文件中未找到 DEEPSEEK_API_KEY。")
    else:
        print("DeepSeek API Key 已成功读取。")

        print("正在初始化DeepSeek客户端...")
        # We point the OpenAI client to DeepSeek's servers
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com" # <-- This is the key part
        )
        print("客户端初始化成功。")

        print("正在发送测试请求到DeepSeek服务器，请稍候...")

        messages = [
            {"role": "system", "content": "你是一位富有同情心和创造力的故事大师。"},
            {"role": "user", "content": "请用中文讲一个关于勇气的一句话短故事。"}
        ]

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages
        )

        story = response.choices[0].message.content

        print("--- 线路测试成功！---")
        print("AI的回复是：\n", story)

except Exception as e:
    print(f"--- 线路测试失败！---")
    print(f"详细错误报告: {e}")