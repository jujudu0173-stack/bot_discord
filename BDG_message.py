import requests
import schedule
import time

WEBHOOK_URL = "COLLE_ICI_TON_URL_DU_WEBHOOK"

def send_message():
    data = {
        "content": "Ceci est mon message quotidien ! 🎉"
    }
    response = requests.post(WEBHOOK_URL, json=data)
    if response.status_code == 204:
        print("Message envoyé ✅")
    else:
        print(f"Erreur {response.status_code} : {response.text}")

# Programme tous les jours à 20h00
schedule.every().day.at("20:00").do(send_message)

print("Script en cours…")
while True:
    schedule.run_pending()
    time.sleep(1)