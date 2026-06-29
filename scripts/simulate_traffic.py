import time
import random
import requests

API_URL = "http://127.0.0.1:8080/api/complaints"

CUSTOMERS = ["Alice Smith", "Bob Johnson", "Charlie Davis", "Diana Prince", "Evan Wright", "Fiona Gallagher", "George Costanza"]

COMPLAINTS = [
    "I was double charged on my invoice this month! I need a refund immediately.",
    "The app keeps crashing when I try to login. It is completely broken.",
    "My package is missing, tracking says delivered but it's not here.",
    "I have a question about my account settings.",
    "I will sue you if you don't cancel my subscription. This is unacceptable fraud!",
    "Your service is terrible. The loading times are so slow.",
    "Thanks for the help yesterday.",
    "The billing page is showing an error when I enter my credit card.",
    "Where is my box? It is 3 days late.",
    "I want to upgrade my plan, how do I do that?",
    "Emergency! Someone hacked my account and made a payment.",
]

def simulate():
    print("Starting simulation... Press Ctrl+C to stop.")
    try:
        while True:
            complaint_text = random.choice(COMPLAINTS)
            customer = random.choice(CUSTOMERS)
            
            payload = {
                "customer_name": customer,
                "text": complaint_text
            }
            
            try:
                response = requests.post(API_URL, json=payload)
                if response.status_code == 200:
                    print(f"Sent: {customer} -> {complaint_text[:30]}...")
                else:
                    print(f"Error: {response.status_code}")
            except requests.exceptions.ConnectionError:
                print("Connection error. Is the server running?")
            
            # Wait a random time between 2 to 7 seconds before sending the next complaint
            time.sleep(random.uniform(2, 7))
    except KeyboardInterrupt:
        print("Simulation stopped.")

if __name__ == "__main__":
    simulate()
