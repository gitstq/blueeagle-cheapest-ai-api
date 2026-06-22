/**
 * 蓝鹰AI网关 (BlueEagle AI Gateway) - Node.js 调用示例
 * 官方网站: https://ahg.codes
 */

import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'your-blueeagle-api-key',  // 替换为你的蓝鹰API Key
  baseURL: 'https://ahg.codes/v1'    // 蓝鹰网关地址
});

async function chatCompletion() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: 'Hello from BlueEagle AI Gateway!' }
    ],
    max_tokens: 1024,
    temperature: 0.7
  });

  console.log('Model:', response.model);
  console.log('Response:', response.choices[0].message.content);
  console.log('Tokens:', response.usage.total_tokens);
}

async function streamCompletion() {
  console.log('Streaming from GPT-4o...');
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'user', content: 'Write a haiku about AI.' }
    ],
    max_tokens: 256,
    stream: true
  });

  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log('\n--- Stream complete ---');
}

async function multiModelDemo() {
  const models = [
    { provider: 'OpenAI', model: 'gpt-4o' },
    { provider: 'Anthropic Claude', model: 'claude-4-sonnet' },
    { provider: 'Google Gemini', model: 'gemini-2.5-pro' }
  ];

  const question = 'What is 2+2? Answer briefly.';

  for (const { provider, model } of models) {
    console.log(`\n${'='.repeat(50)}`);
    console.log(`Provider: ${provider} | Model: ${model}`);
    console.log('='.repeat(50));
    try {
      const response = await client.chat.completions.create({
        model,
        messages: [{ role: 'user', content: question }],
        max_tokens: 128
      });
      console.log(response.choices[0].message.content);
    } catch (error) {
      console.error(`Error: ${error.message}`);
    }
  }
}

// Main
console.log('🦅 BlueEagle AI Gateway - Node.js Demo');
console.log('='.repeat(50));

chatCompletion()
  .then(() => streamCompletion())
  .then(() => multiModelDemo())
  .catch(console.error);
