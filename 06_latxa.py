import utils

import os, requests
from dotenv import load_dotenv
load_dotenv()
r = requests.get("https://api.github.com/user",
    headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"})
print(r.status_code, r.json().get("login"))

client, MODEL_NAME = utils.getModel() 

response = client.chat.completions.create(
    model=MODEL_NAME,
    temperature=0.7,
    n=2,
    messages=[
        {"role": "system", "content": "eres un asistente experto en python"},
        {"role": "user", "content": "qué estructuras de python conoces?"},
    ],
)

for i, c in enumerate(response.choices):
    print(f"--- Respuesta {i+1} ---")
    print(c.message.content)


