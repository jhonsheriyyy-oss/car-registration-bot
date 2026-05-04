import os
from dotenv import load_dotenv
from telegram import Update, ReplyKeyboardRemove
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ConversationHandler,
    ContextTypes
)

from database import Session, CarRegistration

# 🔥 Load token from token.env (IMPORTANT CHANGE)
load_dotenv("token.env")
TOKEN = os.getenv("BOT_TOKEN")

# Debug (remove later)
print("TOKEN:", TOKEN)

PLATE, OWNER, MODEL, YEAR, CHASSIS, ENGINE = range(6)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚗 Welcome to Car Registration Bot!\n\n"
        "Use /register to start registration.\n"
        "Use /cancel to stop anytime."
    )

async def register_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Enter Plate Number:",
        reply_markup=ReplyKeyboardRemove()
    )
    return PLATE

async def plate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['plate'] = update.message.text
    await update.message.reply_text("Owner Name:")
    return OWNER

async def owner(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['owner'] = update.message.text
    await update.message.reply_text("Vehicle Model:")
    return MODEL

async def model(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['model'] = update.message.text
    await update.message.reply_text("Manufacturing Year:")
    return YEAR

async def year(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['year'] = update.message.text
    await update.message.reply_text("Chassis Number:")
    return CHASSIS

async def chassis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['chassis'] = update.message.text
    await update.message.reply_text("Engine Number:")
    return ENGINE

async def engine(update: Update, context: ContextTypes.DEFAULT_TYPE):
    session = Session()

    new_reg = CarRegistration(
        user_id=update.effective_user.id,
        plate_number=context.user_data['plate'],
        owner_name=context.user_data['owner'],
        vehicle_model=context.user_data['model'],
        year=context.user_data['year'],
        chassis_number=context.user_data['chassis'],
        engine_number=update.message.text,
    )

    session.add(new_reg)
    session.commit()
    session.close()

    await update.message.reply_text(
        "✅ Registration submitted successfully!\n"
        "Status: Pending review."
    )

    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Registration cancelled.")
    return ConversationHandler.END


def main():
    app = Application.builder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("register", register_start)],
        states={
            PLATE: [MessageHandler(filters.TEXT & ~filters.COMMAND, plate)],
            OWNER: [MessageHandler(filters.TEXT & ~filters.COMMAND, owner)],
            MODEL: [MessageHandler(filters.TEXT & ~filters.COMMAND, model)],
            YEAR: [MessageHandler(filters.TEXT & ~filters.COMMAND, year)],
            CHASSIS: [MessageHandler(filters.TEXT & ~filters.COMMAND, chassis)],
            ENGINE: [MessageHandler(filters.TEXT & ~filters.COMMAND, engine)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(conv_handler)

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()