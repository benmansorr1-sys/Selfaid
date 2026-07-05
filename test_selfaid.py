from openai import OpenAI

from openai import OpenAI

client = OpenAI(
    api_key="sk-ws-H.RMMEXIY.HArg.MEQCIGJNbfoPYXR7z-aR-QcFeA9k6-ePLc2xgg5ndzXG0uy8AiAVCY3iyT29qrwVp-Fu9fK4679HIP7sDUnAsjAZPZ8gfw",
    base_url="https://ws-7a1pgbwf8nd59zlm.cn-hongkong.maas.aliyuncs.com/compatible-mode/v1",
)

response = client.chat.completions.create(
    model="qwen3.7-plus",
    messages=[{"role": "user", "content": "Hello from SelfAid!"}]
)

print(response.choices[0].message.content)