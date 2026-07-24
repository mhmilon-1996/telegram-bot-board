import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Start কমান্ড
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("হ্যালো! আমি তোমার টেলিগ্রাম বট চালু আছি।")

# Help কমান্ড
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("কমান্ডসমূহ:\n/start - বট চালু\n/help - সাহায্য")

def main():
    # Bot token পরিবেশ ভেরিয়েবল থেকে নাও
    token = os.getenv("BOT_TOKEN")
    app = Application.builder().token(token).build()

    # কমান্ড হ্যান্ডলার যোগ করো
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    # বট চালাও
    app.run_polling()

if __name__ == "__main__":
    main()
