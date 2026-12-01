import utils

client, MODEL_NAME = utils.getModel() 

messages = [
    {
        "role": "system",
        "content": ("Soy un asistente de enseñanza que ayuda con preguntas de Python."),
    },
]

while True:
    question = input("\nTu pregunta: ")
    print("Enviando pregunta...")

    messages.append({"role": "user", "content": question})
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=1,
        max_tokens=400,
        top_p=0.95,
        frequency_penalty=0,
        presence_penalty=0,
        stop=None,
    )
    bot_response = response.choices[0].message.content
    messages.append({"role": "assistant", "content": bot_response})

    print("Respuesta: ")
    print(bot_response)
