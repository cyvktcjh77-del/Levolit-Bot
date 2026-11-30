
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📝 طلب الانضمام", callback_data="join")],
        [InlineKeyboardButton("📚 مهام التدقيق", callback_data="tasks")],
        [InlineKeyboardButton("⭐ التقييمات", callback_data="reviews")],
        [InlineKeyboardButton("💌 تواصل معنا", callback_data="contact")],
    ]

    await update.message.reply_text(
        "𓂃 ࣪˖ ִֶָ ♡ أهلاً بكِ في Levolit Bot ♡\n\n"
        "المساعد الرسمي لفريق التدقيق.\n"
        "اختاري الخدمة التي تريدينها:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    messages = {
        "join": "📝 قريباً: نموذج طلب الانضمام لفريق Levolit.",
        "tasks": "📚 قريباً: نظام مهام التدقيق.",
        "reviews": "⭐ قريباً: نظام التقييمات.",
        "contact": "💌 قريباً: التواصل مع الإدارة.",
    }

    await query.message.reply_text(messages.get(query.data, "أهلاً بكِ في Levolit!"))

def main():
    token = os.environ["BOT_TOKEN"]

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    print("Levolit Bot is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
