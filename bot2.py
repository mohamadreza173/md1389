from telegram.ext import Application, CommandHandler

TOKEN = "8530159700:AAGgWjhSYYRpvdYWp9-7TJtE1tzFaPyW8H4"

# دستور /start
async def start(update, context):
    await update.message.reply_text("سلام 👋 خوش اومدی!")

# دستور /price
async def price(update, context):
    if context.args:
        symbol = context.args[0].upper()
        await update.message.reply_text(f"قیمت {symbol} رو بعداً اینجا می‌گیریم...")
    else:
        await update.message.reply_text("لطفاً نماد ارز رو وارد کن. مثال: /price BTC")

def main():
    # به جای Updater از Application استفاده می‌کنیم
    app = Application.builder().token(TOKEN).build()

    # اضافه کردن هندلرها
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("price", price))

    # اجرای بات
    app.run_polling()

if __name__ == "__main__":
    main()