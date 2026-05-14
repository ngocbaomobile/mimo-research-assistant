import os
import logging
import asyncio
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

from agent.researcher import MiMoResearcher

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

load_dotenv()

researcher = MiMoResearcher()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles the /start command.
    """
    welcome_text = (
        "👋 Welcome to **MiMo Research Assistant**!\n\n"
        "I can help you perform deep research on any topic using real-time web search "
        "and MiMo V2.5 Pro's advanced reasoning.\n\n"
        "Just send me a topic or a question to begin!"
    )
    await update.message.reply_text(welcome_text, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles user queries by triggering the research agent.
    """
    query = update.message.text
    if not query:
        return

    # Send a typing indicator
    await update.message.reply_chat_action(action="typing")
    status_msg = await update.message.reply_text("🔍 *Searching web and analyzing data...*", parse_mode='Markdown')

    try:
        # Perform research
        report = await researcher.perform_research(query)
        
        # Split report if it's too long for Telegram (4096 chars)
        if len(report) > 4000:
            for i in range(0, len(report), 4000):
                await update.message.reply_text(report[i:i+4000], parse_mode='Markdown')
        else:
            await update.message.reply_text(report, parse_mode='Markdown')
            
    except Exception as e:
        await update.message.reply_text(f"❌ An error occurred: {str(e)}")
    finally:
        await status_msg.delete()

if __name__ == '__main__':
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        print("CRITICAL: TELEGRAM_BOT_TOKEN not found in environment.")
    else:
        app = ApplicationBuilder().token(token).build()
        
        app.add_handler(CommandHandler('start', start))
        app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
        
        print("🚀 MiMo Research Assistant is running...")
        app.run_polling()
