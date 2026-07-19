import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

SYSTEM_INSTRUCTION = "You are a helpful customer support assistant. Use the reference document below to answer the customer's question."

# Step 1: read the "knowledge" file from disk
with open("store_policy.txt", "r") as f:
    document_text = f.read()

# Step 2: ask the user what they want to know
user_question = input("Ask a question about our store policy: ")

# Step 3: glue the document and the question together into one prompt
full_prompt = f"Reference document:\n{document_text}\n\nCustomer question: {user_question}"

chat = client.chats.create(
    model="gemini-flash-lite-latest",
    config={"system_instruction": SYSTEM_INSTRUCTION},
)

response = chat.send_message(full_prompt)
print("\nBot:", response.text)