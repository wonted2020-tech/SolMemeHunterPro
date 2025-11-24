
        import os, time, requests
        from datetime import datetime

        TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
        CHAT_ID = os.getenv("CHAT_ID")
        BIRDEYE_API_KEY = os.getenv("BIRDEYE_API_KEY")

        BIRDEYE_API = "https://public-api.birdeye.so/public/defi/tokenlist"
        HEADERS = {"X-API-KEY": BIRDEYE_API_KEY}

        def send_telegram(msg):
            url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
            payload = {"chat_id": CHAT_ID, "text": msg, "parse_mode": "HTML"}
            try:
                requests.post(url, data=payload)
            except Exception as e:
                print("Telegram error:", e)

        def check_new_memecoins():
            try:
                res = requests.get(BIRDEYE_API, headers=HEADERS, timeout=10)
                data = res.json().get('data', [])
                new_tokens = [t for t in data if t.get('symbol') and 'dog' in t['symbol'].lower()]
                for token in new_tokens[:5]:  # نمونه تا ۵ توکن جدید
                    name = token.get('name', '')
                    symbol = token.get('symbol', '')
                    addr = token.get('address', '')
                    msg = f"🚀 New Solana MemeCoin detected!
Name: {name}
Symbol: {symbol}
Address: {addr}"
                    send_telegram(msg)
            except Exception as e:
                print("Birdeye error:", e)

        if __name__ == "__main__":
            send_telegram("✅ SolMemeHunterPro Cloud Bot is now active!")
            while True:
                check_new_memecoins()
                time.sleep(300)
