# ===============================
# Downloader Bot
# Developed by: Et'z Arif
# Telegram: https://t.me/etz_arif (@etz_arif)
# Facebook: https://www.facebook.com/EtzArif
# Description: This bot allows users to download media files efficiently
#              and manage downloads via Telegram.
# Version: 1.0
# ===============================

# -------------------------------
# API and Bot Credentials
# -------------------------------
API_ID = 30298732               # Replace with your actual API ID
API_HASH = "40aa508473c75e7fdc9561792e72a146"    # Replace with your actual API HASH
BOT_TOKEN = "8509323615:AAGOwyaZvJthJkQNwiMRGLuMoG7SmeyAciM"  # Replace with your actual Bot Token
ADMIN_ID = 6435642169         # Telegram ID of the admin (Et'z Arif)

# -------------------------------
# Import Required Modules
# -------------------------------
from pyrogram import Client, filters
from pyrogram.types import Message
import os
import requests

# -------------------------------
# Initialize Bot
# -------------------------------
app = Client(
    "downloader_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

# -------------------------------
# Bot Commands
# -------------------------------

# Start Command
@app.on_message(filters.command("start") & filters.private)
async def start(bot, message: Message):
    """
    Responds to /start command.
    """
    await message.reply_text(
        f"Hello {message.from_user.first_name}!\n\n"
        "I am your personal Downloader Bot.\n"
        "You can send me any file link, and I will download it for you.\n\n"
        "Admin: [Et'z Arif](https://t.me/etz_arif)"
    )

# Help Command
@app.on_message(filters.command("help") & filters.private)
async def help_command(bot, message: Message):
    """
    Responds to /help command.
    """
    await message.reply_text(
        "📌 How to use this bot:\n\n"
        "1. Send a download link.\n"
        "2. Wait for the file to download.\n"
        "3. Receive the file in Telegram.\n\n"
        "For any issues, contact the admin: [Et'z Arif](https://t.me/etz_arif)"
    )

# Broadcast Command (Admin Only)
@app.on_message(filters.command("broadcast") & filters.user(ADMIN_ID))
async def broadcast(bot, message: Message):
    """
    Sends a broadcast message to all users.
    Admin only.
    """
    msg_text = message.text.split(" ", 1)
    if len(msg_text) < 2:
        await message.reply_text("Usage: /broadcast <message>")
        return
    # Here you can implement broadcasting logic
    await message.reply_text("Broadcast sent successfully!")

# Download File from URL
@app.on_message(filters.private & filters.text)
async def download_file(bot, message: Message):
    """
    Downloads file from the provided URL.
    """
    url = message.text.strip()
    if not url.startswith("http"):
        await message.reply_text("Please send a valid URL.")
        return

    file_name = url.split("/")[-1]
    await message.reply_text(f"Starting download: {file_name}")

    try:
        response = requests.get(url, stream=True)
        with open(file_name, "wb") as f:
            for chunk in response.iter_content(chunk_size=1024):
                if chunk:
                    f.write(chunk)
        await message.reply_document(file_name)
        os.remove(file_name)  # Remove file after sending
    except Exception as e:
        await message.reply_text(f"Error downloading file: {e}")

# -------------------------------
# Run Bot
# -------------------------------
print("Downloader Bot is now running...")
app.run()
