import os
import time
from twilio.rest import Client
from dotenv import load_dotenv

# Load environment variables from .env (works locally, Render uses env vars directly)
load_dotenv()

# Read Twilio credentials from environment variables
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_NUMBER")      # changed
TWILIO_TO_NUMBER = os.getenv("RECEIVER_NUMBER")

# Sanity check for missing credentials
if not all([TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM_NUMBER, TWILIO_TO_NUMBER]):
    print("[WARN] Missing one or more Twilio environment variables — please check your .env file.")

def send_stock_update(stock_value, retries=3):
    """
    Sends a plain-text SMS update of current stock levels.
    Retries up to `retries` times in case of transient errors.
    """
    message_body = f"Store Update: Current stock = {stock_value} units remaining."
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

    for attempt in range(1, retries + 1):
        try:
            message = client.messages.create(
                from_=TWILIO_FROM_NUMBER,
                body=message_body,
                to=TWILIO_TO_NUMBER
            )
            print(f"[INFO] Message sent successfully (SID: {message.sid})")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to send message (Attempt {attempt}/{retries}): {e}")
            time.sleep(2)  # short delay before retry

    print("[FAIL] All attempts to send Twilio message failed.")
    return False
