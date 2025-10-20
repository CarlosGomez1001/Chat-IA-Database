from dotenv import load_dotenv
import os
import openai


# Load variables from .env file
load_dotenv()

# client = openai.OpenAI(api_key="YOUR_API_KEY")
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

messages = [
    {"role": "system", "content": "Eres un asistente útil."}
]

print("Escribe 'salir' para terminar el chat.")

while True:
    user_input = input("Tú: ")
    if user_input.lower() == "salir":
        print("Chat finalizado.")
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )

    assistant_message = response.choices[0].message.content
    print("Asistente:", assistant_message)
    messages.append({"role": "assistant", "content": assistant_message})
