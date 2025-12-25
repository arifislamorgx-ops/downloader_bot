import os
import subprocess
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = "8509323615:AAGOwyaZvJthJkQNwiMRGLuMoG7SmeyAciM"

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 স্বাগতম!\n\n"
        "📥 এই বট দিয়ে HD ভিডিও ডাউনলোড করা যায়:\n"
        "• TikTok\n"
        "• Instagram\n"
        "• Facebook\n"
        "• Pinterest\n\n"
        "👉 শুধু ভিডিও লিংক পাঠান 🎥"
    )

# /about command
async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Multi Video Downloader Bot\n"
        "👨‍💻 Developer: Baby\n"
        "🔗 Facebook: https://facebook.com/YourUsername\n"
        "⚙️ Made with Python + Termux"
    )

# Video downloader
async def downloader(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if not url.startswith("http"):
        await update.message.reply_text("❌ দয়া করে একটি সঠিক ভিডিও লিংক পাঠাও")
        return

    status = await update.message.reply_text("⏳ ভিডিও ডাউনলোড হচ্ছে...")

    output_template = f"{DOWNLOAD_DIR}/%(title).80s.%(ext)s"

    command = [
        "yt-dlp",
        "-f", "bv*+ba/best",
        "--merge-output-format", "mp4",
        "-o", output_template,
        url
    ]

    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError:
        await status.edit_text("❌ ডাউনলোড ব্যর্থ! ভিডিওটি হয়তো private বা restricted")
        return

    files = sorted(
        [os.path.join(DOWNLOAD_DIR, f) for f in os.listdir(DOWNLOAD_DIR)],
        key=os.path.getmtime,
        reverse=True
    )

    if not files:
        await status.edit_text("❌ কোনো ভিডিও পাওয়া যায়নি")
        return

    video_path = files[0]

    await status.edit_text("📤 HD ভিডিও পাঠানো হচ্ছে...")

    await update.message.reply_video(
        video=open(video_path, "rb"),
        supports_streaming=True
    )

    os.remove(video_path)

# App setup
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("about", about))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, downloader))

print("🤖 Multi Video Downloader Bot চলছে...")
app.run_polling()
