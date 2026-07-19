import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

SYSTEM_INSTRUCTION = "You are a friendly, concise assistant."

chat = client.chats.create(
    model="gemini-flash-latest",
    config={"system_instruction": SYSTEM_INSTRUCTION},
)

print("Chatbot ready. Type 'quit' to stop.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = chat.send_message(user_input)
    print("Bot:", response.text)