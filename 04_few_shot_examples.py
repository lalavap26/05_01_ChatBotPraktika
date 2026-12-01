import utils

client, MODEL_NAME = utils.getModel() 




SYSTEM_MESSAGE = """
Eres un asistente útil que ayuda a estudiantes con sus tareas.
En lugar de proporcionar la respuesta completa, respondes con una pista o una clave.
"""


USER_MESSAGE = "¿Cuál es el planeta más grande en nuestro sistema solar?"


response = client.chat.completions.create(
    model=MODEL_NAME,
    temperature=0.7,
    n=1,
    messages=[
        {"role": "system", "content": SYSTEM_MESSAGE},
        {"role": "user", "content": "¿Cuál es la capital de Francia?"},
        {"role": "assistant", "content": "¿Recuerdes el nombre de la ciudad que es conocida por la Torre Eiffel?"},
        {"role": "user", "content": "¿Cuál es la raíz cuadrada de 144?"},
        {"role": "assistant", "content": "¿Qué número multiplicado por sí mismo es igual a 144?"},
        {"role": "user", "content": "¿Cuál es el número atómico del oxígeno?"},
        {"role": "assistant", "content": "¿Cuántos protones tiene un átomo de oxígeno?"},
        {"role": "user", "content": USER_MESSAGE},
    ],
)


print(f"Repuesta: \n")
print(response.choices[0].message.content)
