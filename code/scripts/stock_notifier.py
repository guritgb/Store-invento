import time
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.notification import send_stock_update

def get_current_stock():
    # TODO: Replace with the actual logic to fetch stock value from your source
    # For demo, we'll just return a random int
    import random
    return random.randint(10, 100)

def main():
    print("[INFO] Stock notifier started. Sending updates every 2 minutes...")
    while True:
        stock_value = get_current_stock()
        success = send_stock_update(stock_value)
        if success:
            print(f"[LOG] Stock update sent: {stock_value} units")
        else:
            print(f"[LOG] Stock update failed: {stock_value} units")
        time.sleep(120)

if __name__ == "__main__":
    main()
