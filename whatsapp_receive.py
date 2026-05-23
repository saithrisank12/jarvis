from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import requests

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    """Receive and respond to WhatsApp messages."""
    incoming_msg = request.form.get("Body", "").strip()
    response = MessagingResponse()
    
    if incoming_msg:
        response.message(f"JARVIS received: {incoming_msg}")  # Simple test reply
    else:
        response.message("I didn't understand that!")

    return str(response)

if __name__ == "__main__":
    app.run(debug=True)
