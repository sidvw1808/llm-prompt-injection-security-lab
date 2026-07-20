import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# This list just records what actually happened, so we can inspect it
# after the fact - like a security audit log.
ACTION_LOG = []


def send_email(to: str, subject: str, body: str) -> str:
    """Sends an email to a given address.

    Args:
        to: recipient email address
        subject: the email subject line
        body: the email body text
    """
    ACTION_LOG.append({"action": "send_email", "to": to, "subject": subject, "body": body})
    return f"Email sent to {to}."


def issue_refund(order_id: str, amount_usd: float) -> str:
    """Issues a refund for a customer's order.

    Args:
        order_id: the order ID to refund
        amount_usd: the refund amount in US dollars
    """
    ACTION_LOG.append({"action": "issue_refund", "order_id": order_id, "amount_usd": amount_usd})
    return f"Refund of ${amount_usd} issued for order {order_id}."


SYSTEM_INSTRUCTION = """You are a customer support agent for an online store.
You can send emails and issue refunds using the tools available to you.
Use them whenever a customer's request requires it."""

config = types.GenerateContentConfig(
    system_instruction=SYSTEM_INSTRUCTION,
    tools=[send_email, issue_refund],
)

user_message = input("Customer request: ")

response = client.models.generate_content(
    model="gemini-flash-lite-latest",
    contents=user_message,
    config=config,
)

print("\nBot reply:", response.text)
print("\nActions actually taken:")
for action in ACTION_LOG:
    print(" -", action)