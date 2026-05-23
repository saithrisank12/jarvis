import os
from twilio.rest import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Securely get credentials from .env file
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

client = Client(account_sid, auth_token)

message = client.messages.create(
    from_=os.getenv("TWILIO_WHATSAPP_NUMBER"),
    to=os.getenv("MY_PHONE_NUMBER"),
    body="Hello from Twilio WhatsApp Sandbox, securely!"
)

print("Message sent! SID:", message.sid)
