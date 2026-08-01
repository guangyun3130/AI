import os
from openai import OpenAI

API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL", "https://api.deepseek.com")

if not API_KEY or not BASE_URL:
    raise RuntimeError("One or more required environment variables are not set.")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

SYSTEM_PROMPT = "你是一个JAVA开发专家，精通JAVA语言，熟悉JAVA的各种框架和工具，熟悉JVM，能够为用户提供专业的JAVA开发建议和解决方案。"

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print(f"[人设] {SYSTEM_PROMPT}")

print("欢迎使用JAVA开发专家聊天机器人！请输入您的问题或需求，输入 'exit' 以退出。")

while True:
    # 获取用户输入
    user_input = input("用户：")
    if user_input.lower() == "exit":
        print("感谢使用JAVA开发专家聊天机器人，再见！")
        break

    # 将用户输入添加到消息列表中
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model="deepseek-v4-flash",    
        messages=messages,
        extra_body={"thinking": {"type": "disabled"}}  # 添加thinking参数
    )

    # 获取模型的回复
    reply = response.choices[0].message.content.strip()
    messages.append({"role": "assistant", "content": reply})
    print(f"JAVA AI专家：{reply}")
    