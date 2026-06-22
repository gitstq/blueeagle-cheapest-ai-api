#!/bin/bash
# 蓝鹰AI网关 (BlueEagle AI Gateway) - cURL 调用示例
# 官方网站: https://ahg.codes

API_KEY="your-blueeagle-api-key"
BASE_URL="https://ahg.codes/v1"

echo "🦅 BlueEagle AI Gateway - cURL Demo"
echo "================================================"

# 1. GPT-4o 基础调用
echo -e "\n📝 [1] GPT-4o Chat Completion:"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Say hello in 5 languages."}
    ],
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || echo "(Install python3 for formatted output)"

# 2. Claude 调用
echo -e "\n📝 [2] Claude 4 Sonnet:"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-4-sonnet",
    "messages": [
      {"role": "user", "content": "What is the BlueEagle AI Gateway?"}
    ],
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || echo "(Install python3 for formatted output)"

# 3. Gemini 调用
echo -e "\n📝 [3] Gemini 2.5 Pro:"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in 2 sentences."}
    ],
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || echo "(Install python3 for formatted output)"

# 4. 查看可用模型列表
echo -e "\n📝 [4] List Available Models:"
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null || echo "(Install python3 for formatted output)"

echo -e "\n✅ Demo complete! Visit https://ahg.codes for more info."
