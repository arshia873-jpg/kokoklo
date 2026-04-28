import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import re

BOT_TOKEN = "8697825771:AAGz22IAGxfsRElaGOMSGmBK6av0cFica28"  # توکنت

async def start(update: Update, context):
    await update.message.reply_text("🎬 لینک یوتیوب بفرست!\nمن بهت **لینک آماده** میدم 👍")

async def handle_url(update: Update, context):
    url = update.message.text.strip()
    
    if 'youtube.com' not in url and 'youtu.be' not in url:
        await update.message.reply_text("❌ فقط یوتیوب!")
        return
    
    # لینک‌های آماده برای کپی
    await update.message.reply_text(
        f"🔗 **لینک تو:**\n`{url}`\n\n"
        f"📋 **مرحله 1:** این لینک رو تو @topsaverbot** بفرست:\n"
        f"`{url}`\n\n"
        f"🎛️ **720p** انتخاب کن\n\n"
        f"📤 **مرحله 2:** فایل رو Forward** کن به **@googledriveit_bot**\n"
        f"🔘 **Upload with same name** بزن\n\n"
        f"✅ **تمام!**",
        parse_mode='Markdown'
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_url))
    
    print("🤖 بات ساده آماده!")
    app.run_polling(drop_pending_updates=True)

if __name__ == '__main__':
    main()