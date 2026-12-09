# Cloud Counselage AI Chatbot

An AI-powered chatbot developed as part of the Cloud Counselage Internship Project. It helps users get internship-related information through an interactive web interface and Telegram.

## Features
- FAQ-based question answering.
- Gemini AI integration for new and general questions.
- FastAPI-based web chatbot.
- Telegram bot integration.
- Browser-based voice input and text-to-speech.
- Modular Python architecture.

## Technologies Used
Python, Google Gemini AI, FastAPI, HTML, CSS, JavaScript, Telegram Bot API, and JSON.

## Installation

1. Clone the repository:
   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file and add your API credentials:
   ```env
   GEMINI_API_KEY=your_api_key
   TELEGRAM_BOT_TOKEN=your_bot_token
   ```

4. Run the web application:
   ```bash
   uvicorn app.main:app --reload
   ```

5. Run the Telegram bot in a separate terminal:
   ```bash
   python -m app.telegram_bot
   ```

## Project Structure
- `app/main.py` – FastAPI application.
- `app/telegram_bot.py` – Telegram bot.
- `app/services/` – Chatbot, FAQ and AI services.
- `app/knowledge_base/` – FAQ knowledge base.
- `app/templates/` – Web chatbot interface.
- `tests/` – Test files.

## Security
API keys and bot tokens are stored in environment variables. Never upload your `.env` file to GitHub.

## Author
**Kusum Kumawat**

Developed as part of the Cloud Counselage Internship Project.
