import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("AI Chatbot (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    try:
        response = client.responses.create(
            model="gpt-5-nano",
            input=user_input
        )

        print("Bot:", response.output_text)

    except Exception as e:
        print("Error:", e)
