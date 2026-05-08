import os
import requests

from dotenv import load_dotenv

from telegram import Update

from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters
)

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

API_URL = "http://127.0.0.1:8000/api/upload-receipt/"


async def handle_photo(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    try:

        # Get highest quality image
        photo = update.message.photo[-1]

        # Download image
        file = await photo.get_file()

        path = "receipt.jpg"

        await file.download_to_drive(path)

        # Send to FastAPI backend
        with open(path, "rb") as f:

            response = requests.post(
                API_URL,
                files={"file": f}
            )

        data = response.json()

        print(data)

        # Handle duplicate receipt
        if "message" in data:

            await update.message.reply_text(
                f"⚠️ {data['message']}"
            )

            return

        structured = data.get("structured", {})

        reply = f"""
✅ Receipt Processed

🏪 Merchant: {structured.get("merchant")}
💰 Amount: ${structured.get("total_amount")}
📅 Date: {structured.get("date")}
📂 Category: {data.get("category")}
"""

        await update.message.reply_text(reply)

    except Exception as e:

        print("BOT ERROR:", str(e))

        await update.message.reply_text(
            "❌ Failed to process receipt"
        )


# Create Telegram app
app = ApplicationBuilder().token(
    BOT_TOKEN
).build()


# Add image handler
app.add_handler(
    MessageHandler(
        filters.PHOTO,
        handle_photo
    )
)

print("🤖 Telegram bot is running...")


# Start bot
app.run_polling()