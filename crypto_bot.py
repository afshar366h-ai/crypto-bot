import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# گرفتن توکن و چت آیدی از Environment Variables
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

# کمکی: گرفتن قیمت بیت‌کوین از CoinGecko
def get_btc_price():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {"ids": "bitcoin", "vs_currencies": "usd"}
    r = requests.get(url, params=params)
    data = r.json()
    return data["bitcoin"]["usd"]

# دستور /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! 😎 من بات پیش‌بینی رمزارز هستم. دستور /price رو بزن برای قیمت بیت‌کوین.")

# دستور /price
async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    btc_price = get_btc_price()
    await update.message.reply_text(f"💰 قیمت الان بیت‌کوین: {btc_price} دلار")

if __name__ == "__main__":
    if not TELEGRAM_TOKEN:
        print("❌ TELEGRAM_TOKEN در Environment Variables تنظیم نشده!")
        exit()

    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("price", price))

    print("✅ Bot is running...")
    app.run_polling()
