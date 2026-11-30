import os

from openai import OpenAI

# La cle API n'est JAMAIS ecrite dans le code.
# Avant de lancer le script, definir la variable d'environnement :
#   Windows (PowerShell) : $env:DASHSCOPE_API_KEY = "votre-cle"
#   Linux / macOS        : export DASHSCOPE_API_KEY="votre-cle"
client = OpenAI(
    api_key=os.environ["DASHSCOPE_API_KEY"],
    base_url="https://ws-7a1pgbwf8nd59zlm.cn-hongkong.maas.aliyuncs.com/compatible-mode/v1",
)

response = client.chat.completions.create(
    model="qwen3.7-plus",
    messages=[{"role": "user", "content": "Hello from SelfAid!"}],
)

print(response.choices[0].message.content)
