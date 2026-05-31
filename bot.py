from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8845082809:AAFrdyvgy8AeNjyc6li6eDMLvKomoK8bFow"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Saya BlazeAssistBot 🔥")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
