import utils

client, MODEL_NAME = utils.getModel() 

response = client.chat.completions.create(
    model=MODEL_NAME,
    temperature=0.7,
    messages=[{"role": "user", "content": "Explica cómo funcionan los LLM en un solo párrafo."}],
)

explanation = response.choices[0].message.content
print("Explicación: ", explanation)
response = client.chat.completions.create(
    model=MODEL_NAME,
    temperature=0.7,
    messages=[
        {
            "role": "user",
            "content": (
                "Eres un editor. Revisa la explicación y proporciona comentarios detallados sobre claridad, coherencia "
                "y cautivación (pero no la edites tú mismo):\n\n"
            )
            + explanation,
        }
    ],
)

feedback = response.choices[0].message.content
print("\n\nRetroalimentación: ", feedback)

response = client.chat.completions.create(
    model=MODEL_NAME,
    temperature=0.7,
    messages=[
        {
            "role": "user",
            "content": (
                "Revisa el artículo utilizando los siguientes comentarios, pero mantenlo a un solo párrafo."
                f"\nExplicación:\n{explanation}\n\nComentarios:\n{feedback}"
            ),
        }
    ],
)

final_article = response.choices[0].message.content
print("\n\nFinal Article: ", final_article)
