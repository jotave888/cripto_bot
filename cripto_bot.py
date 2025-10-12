import requests
import time
import os 

SYMBOL = "BTCUSDT"
BUY_PRICE = "111330"
SELL_PRICE = "111800"

API_URL = "https://testnet.binance.vision"  # ou https://api.binance.com

is_opened = False

def start():
    global is_opened

    try:
        # Busca os candles mais recentes (limit=21, intervalo=15m)
        response = requests.get(f"{API_URL}/api/v3/klines", params={
            "symbol": SYMBOL,
            "interval": "15m",
            "limit": 21
        })
        data = response.json()
        candle = data[-1]
        price = float(candle[4])  # preço de fechamento

        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"Preço atual: {price}")

        if price <= BUY_PRICE and not is_opened:
            print("comprar")
            is_opened = True
        elif price >= SELL_PRICE and is_opened:
            print("vender")
            is_opened = False
        else:
            print("aguardar")

    except Exception as e:
        print("Erro:", e)

# Loop simples a cada 3 segundos
while True:
    start()
    time.sleep(3)