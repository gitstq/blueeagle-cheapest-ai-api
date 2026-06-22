<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### 全球顶尖大模型统一API网关 · 一站式接入所有主流AI模型
### The Unified API Gateway for World-Class AI Models

**🌐 官方网站：[https://ahg.codes](https://ahg.codes)**

> 💡 **One API Key, All Models.** 充1元=1美元官方额度，消耗仅0.09x，极致性价比。

[![0.09x Ultra Low Rate](https://img.shields.io/badge/消耗倍率-0.09x-green?style=for-the-badge)](https://ahg.codes)
[![1:1 Recharge](https://img.shields.io/badge/充值比例-1%3A1-blue?style=for-the-badge)](https://ahg.codes)
[![100% Official Pool](https://img.shields.io/badge/号池-100%25原生官方-orange?style=for-the-badge)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/接口-OpenAI兼容-purple?style=for-the-badge)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/测试-注册即送-yellow?style=for-the-badge)](https://ahg.codes)

---

**🔥 Slogan:**
> **中文：** 蓝鹰AI网关 —— 1元当1美元花，AI模型随便刷
> **English：** BlueEagle AI Gateway — Pay 1 CNY, Get 1 USD. All Models, One API.

</div>

---

## 📖 项目简介 | About

**蓝鹰AI网关（BlueEagle AI Gateway）** 是一个面向全球开发者的高质量AI大模型API中转服务。我们提供 **OpenAI、Anthropic Claude、Google Gemini** 等全球顶尖大模型的统一接入服务，完全兼容OpenAI接口规范，**零代码迁移**即可使用。

### 为什么选择蓝鹰？| Why BlueEagle?

| 特性 | 蓝鹰AI网关 | 其他中转站 |
|------|-----------|-----------|
| 充值比例 | **1:1**（1元=1美元） | 通常 5:1 ~ 10:1 |
| 消耗倍率 | **0.09x**（官方9%） | 通常 0.5x ~ 1.0x |
| 号池来源 | **100%原生官方号池** | 共享/掺假/二次中转 |
| 故障切换 | 毫秒级自动切换 | 无或手动切换 |
| 兼容性 | **完全兼容OpenAI接口** | 部分兼容 |
| 测试额度 | **注册即送** | 通常无 |
| 额度有效期 | **永久有效，不清零** | 通常30天过期 |

---

## ✨ 核心优势 | Core Advantages

### 💰 0.09x 极致低价 | Ultra-Low 0.09x Rate
消耗仅为官方定价的 **9%**。例如：GPT-4o 官方 $5/1M tokens，蓝鹰仅需 **$0.45/1M tokens**。按量计费，用多少付多少，额度**永久有效、不清零**。

### 💵 1:1 充值比例 | 1:1 Recharge Rate
**充1元人民币 = 1美元官方额度**。无需汇率换算，充值即到账，无任何隐藏费用。

### 🔒 100% 原生官方号池 | 100% Official API Pool
所有模型请求均通过**原生官方API账号池**处理，无掺假、无共享、无二次中转。多账号智能负载均衡 + 毫秒级自动故障切换，确保高可用性。

### 🔌 零代码迁移 | Zero-Code Migration
完全兼容 **OpenAI API 接口规范**，只需修改 `base_url`，无需修改任何代码逻辑。支持 Python、Node.js、curl 等所有主流调用方式。

### 🎁 免费测试 | Free Trial
注册即送测试额度，无需绑定支付方式即可体验所有模型。

---

## 📋 支持模型 | Supported Models

| 模型系列 | 支持模型 | 状态 |
|---------|---------|------|
| **OpenAI GPT** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, o1, o1-mini, o3-mini | ✅ 已支持 |
| **Anthropic Claude** | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus, Claude 3 Sonnet | ✅ 已支持 |
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro, Gemini 1.5 Flash | ✅ 已支持 |
| **Antigravity** | Antigravity 全系列 | ✅ 已支持 |
| **DeepSeek** | DeepSeek-V3, DeepSeek-R1 | 🔜 即将支持 |
| **通义千问** | Qwen-Max, Qwen-Plus | 🔜 即将支持 |
| **Meta Llama** | Llama 3, Llama 3.1 | 🔜 即将支持 |

> 📌 持续更新中，更多模型即将上线！访问 [https://ahg.codes](https://ahg.codes) 查看最新模型列表。

---

## 🚀 快速开始 | Quick Start

### 1. 获取API密钥 | Get Your API Key

前往 [https://ahg.codes](https://ahg.codes) 注册账号，在控制台中获取你的 API Key。注册即送免费测试额度！

### 2. 调用示例 | Usage Examples

只需将 `base_url` 替换为 `https://ahg.codes/v1`，其他参数与 OpenAI API 完全一致。

#### 🐍 Python 示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="your-blueeagle-api-key",  # 替换为你的蓝鹰API Key
    base_url="https://ahg.codes/v1"    # 蓝鹰网关地址
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello! What is BlueEagle AI Gateway?"}
    ],
    max_tokens=1024,
    temperature=0.7
)

print(response.choices[0].message.content)
```

#### 🔧 cURL 示例

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-blueeagle-api-key" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello from BlueEagle!"}
    ],
    "max_tokens": 1024
  }'
```

#### 🟢 Node.js 示例

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'your-blueeagle-api-key',  // 替换为你的蓝鹰API Key
  baseURL: 'https://ahg.codes/v1'    // 蓝鹰网关地址
});

async function main() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: 'Hello from BlueEagle!' }
    ],
    max_tokens: 1024
  });

  console.log(response.choices[0].message.content);
}

main();
```

#### 🐍 Claude 模型调用示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="your-blueeagle-api-key",
    base_url="https://ahg.codes/v1"
)

# 直接使用Claude模型，无需安装anthropic SDK
response = client.chat.completions.create(
    model="claude-4-sonnet",
    messages=[
        {"role": "user", "content": "用中文介绍一下蓝鹰AI网关的优势"}
    ]
)

print(response.choices[0].message.content)
```

#### 🐍 Gemini 模型调用示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="your-blueeagle-api-key",
    base_url="https://ahg.codes/v1"
)

# 使用Gemini模型，同样兼容OpenAI接口
response = client.chat.completions.create(
    model="gemini-2.5-pro",
    messages=[
        {"role": "user", "content": "Explain quantum computing in simple terms"}
    ]
)

print(response.choices[0].message.content)
```

---

## 💰 充值与计费 | Pricing & Billing

### 计费方式 | Billing Model

- **按量计费**：用多少付多少，精确到token级别
- **额度永久有效**：充值的额度永不过期，不清零
- **充值比例 1:1**：充1元人民币 = 1美元官方额度
- **消耗倍率 0.09x**：实际消耗仅为官方定价的9%

### 费用示例 | Cost Example

| 模型 | 官方价格 (per 1M tokens) | 蓝鹰价格 (per 1M tokens) | 节省比例 |
|------|------------------------|-------------------------|---------|
| GPT-4o | $5.00 | **$0.45** | **91%** |
| GPT-4o-mini | $0.60 | **$0.054** | **91%** |
| Claude 4 Sonnet | $3.00 | **$0.27** | **91%** |
| Claude 3.5 Sonnet | $3.00 | **$0.27** | **91%** |
| Gemini 2.5 Pro | $2.50 | **$0.225** | **91%** |
| Gemini 2.0 Flash | $0.10 | **$0.009** | **91%** |

> 💡 **示例**：充值10元人民币 = 10美元额度。调用GPT-4o处理200万tokens，官方需$10，蓝鹰仅需$0.9。10元余额可处理约 **2220万tokens**！

---

## ⚔️ 竞品对比 | Competition Comparison

| 对比维度 | 蓝鹰AI网关 | OpenRouter | API2D | 其他中转站 |
|---------|-----------|------------|-------|-----------|
| **充值比例** | **1:1** | ~7:1 | ~5:1 | 5:1~10:1 |
| **消耗倍率** | **0.09x** | 1.0x | 0.7x~1.0x | 0.5x~1.0x |
| **综合成本** | **极低** | 高 | 中高 | 中~高 |
| **号池质量** | **100%官方原生** | 官方 | 混合 | 不确定 |
| **故障切换** | **毫秒级自动** | 有 | 无 | 通常无 |
| **接口兼容** | **OpenAI完全兼容** | 自有格式 | OpenAI兼容 | 部分兼容 |
| **免费测试** | **✅ 注册即送** | ❌ | ❌ | 通常无 |
| **额度过期** | **永不过期** | 按月 | 按月 | 通常30天 |

---

## 🛠️ 高级特性 | Advanced Features

- **多账号智能负载均衡**：自动分配请求到最优账号，确保速度和稳定性
- **毫秒级故障切换**：检测到异常立即切换，用户无感知
- **请求日志与统计**：完整的调用记录和用量分析
- **速率限制管理**：灵活的并发和频率控制
- **流式输出支持**：完整支持 SSE 流式响应
- **多模态支持**：支持图片、文件等多模态输入

---

## 📞 联系与支持 | Contact & Support

- **官方网站**：[https://ahg.codes](https://ahg.codes)
- **在线客服**：官网右下角在线客服
- **问题反馈**：提交 GitHub Issue 或通过官网联系客服

---

## ⚠️ 免责声明 | Disclaimer

本项目仅供学习和研究使用。使用本服务时，请遵守当地法律法规以及各AI模型提供商的服务条款。本服务不对因使用本服务而产生的任何直接或间接损失承担责任。请合理使用AI服务，不要用于违法用途。

---

<div align="center">

**🦅 蓝鹰AI网关 —— 让每一个开发者都能用得起顶尖AI**

**[立即注册，免费体验](https://ahg.codes)**

⭐ 如果这个项目对你有帮助，请给一个 Star！

</div>
