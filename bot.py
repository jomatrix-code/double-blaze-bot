import requests
import time
import random

TOKEN = "COLE_SEU_TOKEN_AQUI"
CHAT_ID = "2143098370"

def enviar(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": msg}
    requests.post(url, data=data)

cores = ["🔴", "⚫"]
historico = []

while True:
    nova = random.choice(cores)
    historico.append(nova)

    if len(historico) > 6:
        historico.pop(0)

    vermelhos = historico.count("🔴")
    pretos = historico.count("⚫")

    if vermelhos >= 4:
        enviar("⚫ ENTRADA PRETO\nConfiança: 67%")
        time.sleep(60)

    elif pretos >= 4:
        enviar("🔴 ENTRADA VERMELHO\nConfiança: 67%")
        time.sleep(60)

    time.sleep(10)
