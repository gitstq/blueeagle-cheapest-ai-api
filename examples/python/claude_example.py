"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Claude 模型专用示例
通过OpenAI兼容接口调用Claude模型，无需安装anthropic SDK
官方网站: https://ahg.codes
"""

from openai import OpenAI

client = OpenAI(
    api_key="your-blueeagle-api-key",
    base_url="https://ahg.codes/v1"
)


def claude_chat():
    """Claude模型调用 - 与GPT使用完全相同的接口"""
    response = client.chat.completions.create(
        model="claude-4-sonnet",
        messages=[
            {
                "role": "system",
                "content": "你是一个专业的技术顾问，擅长用简洁的语言解释复杂概念。"
            },
            {
                "role": "user",
                "content": "请用中文解释什么是API网关，以及它为什么重要。"
            }
        ],
        max_tokens=2048,
        temperature=0.7
    )

    print(f"Model: {response.model}")
    print(f"Response:\n{response.choices[0].message.content}")
    print(f"\nTokens: input={response.usage.prompt_tokens}, "
          f"output={response.usage.completion_tokens}, "
          f"total={response.usage.total_tokens}")


def claude_stream():
    """Claude流式输出"""
    print("Claude streaming...")
    stream = client.chat.completions.create(
        model="claude-4-sonnet",
        messages=[
            {"role": "user", "content": "写一个Python快速排序算法"}
        ],
        stream=True
    )

    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


if __name__ == "__main__":
    print("🦅 BlueEagle AI Gateway - Claude Demo")
    print("=" * 50)
    claude_chat()
    print("\n" + "=" * 50)
    claude_stream()
