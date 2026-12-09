
import os
import asyncio

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from app.services.chatbot import get_chatbot_response


# Load environment variables
load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "Hello! Welcome to Cloud Counselage Internship Assistant.\n\n"
        "Ask me any question about your internship. "
        "I am here to help you!"
    )


# Handle user messages
async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    question = update.message.text

    await update.message.reply_text("Typing...")

    try:
        answer = await asyncio.to_thread(
            get_chatbot_response,
            question
        )

        if not answer:
            answer = "Sorry, I could not find an answer."

        # Telegram message length limit
        for i in range(0, len(answer), 4000):
            await update.message.reply_text(answer[i:i + 4000])

    except Exception as e:

        print("Telegram chatbot error:", e)

        await update.message.reply_text(
            "Sorry, something went wrong. Please try again."
        )


# Main function
def main():

    if not TELEGRAM_BOT_TOKEN:
        raise ValueError(
            "TELEGRAM_BOT_TOKEN not found in .env file"
        )

    application = (
        Application.builder()
        .token(TELEGRAM_BOT_TOKEN)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    print("Telegram chatbot is running...")

    application.run_polling()


if __name__ == "__main__":
    main()
#python -m app.telegram_bot
#t.me/Cloud_Counselage_bot