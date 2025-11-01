import threading
import subprocess
import os
from dotenv import load_dotenv

# Load env vars at app startup
load_dotenv()

def run_streamlit():
    # Adjust this as needed to run your Streamlit app
    os.system('streamlit run code/app_streamlit_inventory.py')

def run_stock_notifier():
    try:
        subprocess.run(['python', 'code/scripts/stock_notifier.py'], check=True)
    except Exception as e:
        print(f"[ERROR] Stock notifier failed: {e}")

def main():
    notifier_thread = threading.Thread(target=run_stock_notifier, daemon=True)
    notifier_thread.start()
    run_streamlit()

if __name__ == "__main__":
    main()
