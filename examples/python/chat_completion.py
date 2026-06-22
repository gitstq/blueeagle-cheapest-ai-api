"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Python 调用示例
官方网站: https://ahg.codes
"""

from openai import OpenAI

# 初始化客户端 - 只需修改 base_url 即可零代码迁移
client = OpenAI(
    api_key="your-blueeagle-api-key",  # 替换为你的蓝鹰API Key
    base_url="https://ahg.codes/v1"    # 蓝鹰网关地址
)


def chat_completion(model: str = "gpt-4o", messages: list = None):
    """基础对话补全示例"""
    if messages is None:
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello from BlueEagle AI Gateway!"}
        ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=1024,
        temperature=0.7
    )

    print(f"Model: {model}")
    print(f"Response: {response.choices[0].message.content}")
    print(f"Tokens used: {response.usage.total_tokens}")
    return response


def stream_completion(model: str = "gpt-4o"):
    """流式输出示例"""
    print(f"Streaming from {model}...")
    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": "用中文写一首关于AI的诗"}
        ],
        max_tokens=512,
        stream=True
    )

    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n--- Stream complete ---")


def multi_model_demo():
    """多模型调用示例 - 展示蓝鹰网关统一接口的优势"""
    models = {
        "OpenAI": "gpt-4o",
        "Anthropic Claude": "claude-4-sonnet",
        "Google Gemini": "gemini-2.5-pro",
    }

    question = "What is the meaning of life? Answer in one sentence."

    for provider, model in models.items():
        print(f"\n{'='*50}")
        print(f"Provider: {provider} | Model: {model}")
        print(f"{'='*50}")
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": question}],
                max_tokens=256
            )
            print(response.choices[0].message.content)
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    print("🦅 BlueEagle AI Gateway - Python Demo")
    print("=" * 50)

    # 基础调用
    chat_completion("gpt-4o")

    # 流式输出
    stream_completion("gpt-4o")

    # 多模型演示
    multi_model_demo()
