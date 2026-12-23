
import os
import asyncio
import random
import logging

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

MESSAGES = [
    "شنو أكثر شي تتمنى يصير بحياتك؟ ❤️",
    "أكو شخص مشتاقلك وما تعرف!",
    "ابتسم، يمكن اليوم يحمل إلك خبر حلو 🌹",
    "لو عندك أمنية وحدة شنو راح تختار؟",
    "شنو الشي اللي يخليك تفرح بسرعة؟",
    "لا تخلي أحد يقلل من قيمتك.",
    "رسالة إلك: أنت تستاهل كل خير ❤️",
    "منو آخر شخص خلاك تبتسم؟",
    "تتوقع أكو أحد يفكر بيك هسه؟",
    "خلي عندك أمل، القادم أجمل.",
    "شنو أكثر ذكرى ما تنساها؟",
    "إذا تكدر تسافر هسه، وين تروح؟",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.application.bot_data["chat_id"] = update.effective_chat.id
    await update.message.reply_text(
        "أهلاً بيك! ❤️ بوت Tell اشتغل.\n"
        "راح توصلك رسالة عشوائية كل 30 دقيقة."
    )

async def sender(app):
    while True:
        chat_id = app.bot_data.get("chat_id")
        if chat_id:
            try:
                message = random.choice(MESSAGES)
                await app.bot.send_message(
                    chat_id=chat_id,
                    text="💌 رسالة عشوائية من Tell:\n\n" + message
                )
            except Exception:
                logging.exception("Message sending failed")
        await asyncio.sleep(1800)

async def post_init(app):
    app.create_task(sender(app))

def main():
    token = os.environ["BOT_TOKEN"]
    app = (
        Application.builder()
        .token(token)
        .post_init(post_init)
        .build()
    )
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
