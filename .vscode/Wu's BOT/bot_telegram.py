import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram.helpers import escape_markdown
from telegram.constants import ParseMode

# Setup logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# ==============================
# 1. SIMULASI DATABASE VIDEO
# ==============================
# Ini adalah contoh struktur data. Anda bisa ganti dengan database sungguhan seperti SQLite.
VIDEO_DATABASE = {
    "Pilot 01": {
        "title": "Ninjago Pilot Episodes",
        "type": "pilot",
        "seasons": {
            1: ["Episode 1: https://t.me/ninjagosubtitleindo/83"],
            2: ['Episode 2: https://t.me/ninjagosubtitleindo/84'],
            3: ["Episode 3: https://t.me/ninjagosubtitleindo/85"],
            4: ["Episode 4: https://t.me/ninjagosubtitleindo/86"]
        }
    },
    "Season 2": {
        "title": "NINJAGO SEASON 2: ",
        "seasons": {
            1: ["Video 1: HTML Dasar", "Video 2: CSS Styling"],
            2: ["Video 1: JavaScript Intro", "Video 2: DOM Manipulation"]
        }
    }
}

# ==============================
# 2. FUNGSI BOT
# ==============================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani perintah /start"""
    welcome_text = (
        "🎬 Halo, Selamat datang. Disini saya dapat membantu anda untuk menemukan sesuatu yang anda cari!\n\n"
        "Saya bisa membantu Anda menemukan video berdasarkan season.\n"
        "Gunakan perintah:\n"
        "• /list - Lihat semua series yang tersedia\n"
        "• /search <nama_series> - Cari video dalam suatu series\n"
        
    )
    msg = update.effective_message
    if not msg:
        return
    safe = escape_markdown(welcome_text, version=2)
    await msg.reply_text(safe, parse_mode=ParseMode.MARKDOWN_V2)

async def list_series(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani perintah /list - menampilkan semua series"""
    msg = update.effective_message
    if not msg:
        return
    if not VIDEO_DATABASE:
        await msg.reply_text("📭 Database video masih kosong.")
        return
    
    response = "📋 DAFTAR SERIES TERSEDIA:\n\n"
    for series_id, series_info in VIDEO_DATABASE.items():
        response += f"• {series_info['title']}\n"
        total_episodes: int = sum(len(videos) for videos in series_info['seasons'].values())
        response += f"  Jumlah episode: {total_episodes}\n"
        response += f"  Kode: {series_id}\n\n"
    
    response += "Gunakan /search <kode_series> untuk melihat detail."
    safe = escape_markdown(response, version=2)
    await msg.reply_text(safe, parse_mode=ParseMode.MARKDOWN_V2)

async def search_series(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani perintah /search <query>"""
    msg = update.effective_message
    if not msg:
        return
    if not context.args:
        await msg.reply_text("❌ Format: /search <nama_series>\nContoh: /search series_1")
        return

    query = " ".join(context.args).lower()
    await process_search_query(update, query)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani pesan teks biasa"""
    msg = update.effective_message
    if not msg or not msg.text:
        return
    user_message = msg.text.lower()
    
    # Deteksi pola "nama_series season X" atau "nama_series sX"
    if "season" in user_message or " s" in user_message:
        await process_search_query(update, user_message)
    else:
        # Cari series berdasarkan nama
        await process_search_query(update, user_message)

async def process_search_query(update: Update, query: str):
    """Memproses pencarian video berdasarkan query"""
    msg = update.effective_message
    if not msg:
        return
    # Normalisasi query
    query_lower = query.lower()
    
    # Cari series yang cocok
    found_series = []
    for series_id, series_info in VIDEO_DATABASE.items():
        series_title_lower = series_info["title"].lower()
        
        # Cocokkan berdasarkan judul atau kode series
        if (query_lower in series_title_lower or 
            query_lower == series_id.lower() or
            series_title_lower in query_lower):
            found_series.append((series_id, series_info))
    
    # Handle hasil pencarian
    if not found_series:
        await msg.reply_text("❌ Series tidak ditemukan. Gunakan /list untuk melihat semua series.")
        return
    
    if len(found_series) > 1:
        # Tampilkan pilihan jika banyak series cocok
        response = "🔍 Ditemukan beberapa series:\n\n"
        for i, (series_id, series_info) in enumerate(found_series, 1):
            response += f"{i}. {series_info['title']}\n"
        response += "\nSilakan spesifik pencarian Anda."
        safe = escape_markdown(response, version=2)
        await msg.reply_text(safe, parse_mode=ParseMode.MARKDOWN_V2)
        return
    
    # Tampilkan detail series yang ditemukan
    series_id, series_info = found_series[0]
    await display_series_details(update, series_id, series_info, query)

async def display_series_details(update: Update, series_id: str, series_info: dict, original_query: str):
    """Menampilkan detail series dan season tertentu jika diminta"""
    msg = update.effective_message
    if not msg:
        return
    title = series_info["title"]
    seasons = series_info["seasons"]
    
    # Ekstrak nomor season dari query (jika ada)
    season_num = None
    query_lower = original_query.lower()
    
    # Deteksi pola "season X" atau "sX"
    if "season" in query_lower:
        parts = query_lower.split("season")
        if len(parts) > 1 and parts[1].strip().isdigit():
            season_num = int(parts[1].strip())
    elif " s" in query_lower:
        import re
        match = re.search(r's(\d+)', query_lower)
        if match:
            season_num = int(match.group(1))
    
    # Jika user meminta season spesifik
    if season_num and season_num in seasons:
        response = f"🎬 {title} - Season {season_num}\n\n"
        for i, video_title in enumerate(seasons[season_num], 1):
            response += f"{i}. {video_title}\n"
        
        # Tambahkan link atau info tambahan (sesuaikan dengan kebutuhan)
        response += f"\n📁 Total video: {len(seasons[season_num])}"
        safe = escape_markdown(response, version=2)
        await msg.reply_text(safe, parse_mode=ParseMode.MARKDOWN_V2)
    
    # Jika tidak, tampilkan semua season
    else:
        response = f"🎬 {title}\n\n"
        total_episodes = sum(len(videos) for videos in seasons.values())
        response += f"📊 Total Episode: {total_episodes}\n\n"
        
        for season_num, videos in seasons.items():
            response += f"Season {season_num}:\n"
            for i, video_title in enumerate(videos[:3], 1):  # Tampilkan 3 video pertama
                response += f"  {i}. {video_title}\n"
            if len(videos) > 3:
                response += f"  ... dan {len(videos)-3} video lainnya\n"
            response += f"  📌 Gunakan: {title.lower()}\n\n"
        
        response += "🔍 Contoh pencarian:\n"
        response += f"• {title.lower()}\n"
        response += f"• {series_id}\n"
        
        safe = escape_markdown(response, version=2)
        await msg.reply_text(safe, parse_mode=ParseMode.MARKDOWN_V2)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani perintah /help"""
    msg = update.effective_message
    if not msg:
        return
    help_text = """
🤖 BANTUAN BOT PENCARI VIDEO

Perintah Tersedia:
/start - Memulai bot
/list - Lihat semua series video
/search <nama> - Cari series atau kode
/help - Tampilkan pesan bantuan ini

Cara Mencari Video:
1. Lihat daftar series: /list
2. Cari berdasarkan nama atau kode: /search <nama_series> atau /search <kode_series>

Catatan:
- Beberapa series (mis. pilot) hanya memiliki beberapa episode, bukan beberapa season.
- Untuk hasil terbaik, gunakan nama series persis seperti yang tampil di daftar.

Contoh: ninjago pilot episodes
    """
    safe = escape_markdown(help_text, version=2)
    await msg.reply_text(safe, parse_mode=ParseMode.MARKDOWN_V2)

# ==============================
# 3. FUNGSI UTAMA
# ==============================
def main():
    """Menjalankan bot"""
    # Ambil token dari environment variable untuk keamanan
    TOKEN = os.getenv("TELEGRAM_TOKEN")
    if not TOKEN:
        logger.warning("Environment variable TELEGRAM_TOKEN belum diset. Ganti token dengan variabel lingkungan atau tambahkan token sementara untuk pengujian.")

    # Buat application
    token_value = TOKEN or "7648074277:AAFiw-QEKsu5BwtA1vHlUMzuhL2NQU9h5rs"
    application = Application.builder().token(token_value).build()
    
    # Tambahkan handler
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("list", list_series))
    application.add_handler(CommandHandler("search", search_series))
    application.add_handler(CommandHandler("help", help_command))
    
    # Handler untuk pesan teks biasa
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Jalankan bot
    print("🤖 Bot sedang berjalan...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()