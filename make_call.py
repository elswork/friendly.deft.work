import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_phone_number = os.getenv("TWILIO_PHONE_NUMBER")

# Ensure Twilio credentials are set
if not all([account_sid, auth_token, twilio_phone_number]):
    print("Error: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, or TWILIO_PHONE_NUMBER not set in .env")
    exit(1)

# Get the phone number to call from user input
to_phone_number = input("Enter the phone number to call (e.g., +1234567890): ")

# Ensure a valid phone number is provided
if not to_phone_number.startswith('+') or not to_phone_number[1:].isdigit():
    print("Error: Please enter a valid phone number starting with '+' and including the country code.")
    exit(1)

client = Client(account_sid, auth_token)

ngrok_url = os.getenv("NGROK_URL")
if not ngrok_url:
    print("Error: NGROK_URL not set in .env. Please ensure ngrok is running and its URL is in .env")
    exit(1)

try:
    call = client.calls.create(
        to=to_phone_number,
        from_=twilio_phone_number,
        url=f"{ngrok_url}/voice"
    )
    print(f"Call initiated with SID: {call.sid}")
except Exception as e:
    print(f"Error initiating call: {e}")
