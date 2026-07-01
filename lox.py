import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# تنظیماتێ لوگێ
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# توکنێ تە یێ تایبەت
TOKEN = "8988223662:AAGXpaW0vcnjHpRPPfD0PaNx_S67Fg1g43I"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ب خێرهاتی! بۆتی کارێ خۆ دەست پێکر. /ish لێبدە.")

async def ish_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # لێرە پسیارێن تە ب درێژیا ٨٠٠ پیتان دێنە دانان
    await update.message.reply_text("ئەڤە پسیارێن تە یێن گشتی و ئاینی و وەرزشی نە...")

if __name__ == '__main__':
    # دروستکرنا ئەپلیکەیشنێ
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ish", ish_command))
    
    print("بوت یێ کار دکەت و یێ ئامادەیە...")
    app.run_polling()
