from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from chatbot.faq_handler import get_faq_answer
from chatbot.ai_handler import get_ai_response

from chatbot.memory import (
    save_message,
    get_memory
)

from dotenv import load_dotenv
import os
from speech.speech_to_text import convert_voice_to_text
load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "Hello! I am your AI Internship Assistant Bot."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = str(update.message.from_user.id)

    user_message = update.message.text

    faq_response = get_faq_answer(user_message)

    if faq_response:

        response = faq_response

    else:

        save_message(user_id, "user", user_message)

        conversation_history = get_memory(user_id)

        response = get_ai_response(conversation_history)

        save_message(user_id, "assistant", response)

    await update.message.reply_text(response)

async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = str(update.message.from_user.id)

    voice = await update.message.voice.get_file()

    voice_path = "voice_message.ogg"

    await voice.download_to_drive(voice_path)

    try:

        user_message = convert_voice_to_text(voice_path)

        await update.message.reply_text(
            f"You said: {user_message}"
        )

        faq_response = get_faq_answer(user_message)

        if faq_response:

            response = faq_response

        else:

            save_message(user_id, "user", user_message)

            conversation_history = get_memory(user_id)

            response = get_ai_response(conversation_history)

            save_message(user_id, "assistant", response)

        await update.message.reply_text(response)

    except Exception as e:

        await update.message.reply_text(
            "Sorry, I could not understand the voice message."
        )

        print(e)
app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
)
app.add_handler(
    MessageHandler(filters.VOICE, handle_voice)
)
print("Telegram bot is running with memory...")

app.run_polling()