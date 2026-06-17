from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1"
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b:free",
    messages=[
        {
            "role": "user",
            "content": "Say hello in one sentence."
        }
    ]
)

print(response.choices[0].message.content)