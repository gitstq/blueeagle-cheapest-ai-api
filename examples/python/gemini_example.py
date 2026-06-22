"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Gemini 模型专用示例
通过OpenAI兼容接口调用Gemini模型
官方网站: https://ahg.codes
"""

from openai import OpenAI

client = OpenAI(
    api_key="your-blueeagle-api-key",
    base_url="https://ahg.codes/v1"
)


def gemini_chat():
    """Gemini模型调用"""
    response = client.chat.completions.create(
        model="gemini-2.5-pro",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Explain the difference between machine learning and deep learning."
            }
        ],
        max_tokens=2048
    )

    print(f"Model: {response.model}")
    print(f"Response:\n{response.choices[0].message.content}")


if __name__ == "__main__":
    print("🦅 BlueEagle AI Gateway - Gemini Demo")
    print("=" * 50)
    gemini_chat()
