import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Setup logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# ==============================
# 1. SIMULASI DATABASE VIDEO
# ==============================
# Ini adalah contoh struktur data. Anda bisa ganti dengan database sungguhan seperti SQLite.
VIDEO_DATABASE = {
    "series_1": {
        "title": "Tutorial Python Dasar",
        "seasons": {
            1: ["Video 1: Pengenalan Python", "Video 2: Variabel dan Tipe Data", "Video 3: Struktur Kontrol"],
            2: ["Video 1: Fungsi", "Video 2: Modul", "Video 3: Error Handling"],
            3: ["Video 1: OOP Dasar", "Video 2: Inheritance", "Video 3: Polymorphism"]
        }
    },
    "series_2": {
        "title": "Belajar Web Development",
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
        "🎬 Bot Pencari Video per Season\n\n"
        "Saya bisa membantu Anda menemukan video berdasarkan season.\n"
        "Gunakan perintah:\n"
        "• /list - Lihat semua series yang tersedia\n"
        "• /search <nama_series> - Cari video dalam suatu series\n"
        "• Atau ketik nama series langsung\n"
        "Contoh: Tutorial Python Dasar season 2"
    )
    if update.message:
        await update.message.reply_text(welcome_text, parse_mode='Markdown')

async def list_series(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani perintah /list - menampilkan semua series"""
    if not update.message:
        return
    if not VIDEO_DATABASE:
        await update.message.reply_text("📭 Database video masih kosong.")
        return
    
    response = "📋 DAFTAR SERIES TERSEDIA:\n\n"
    for series_id, series_info in VIDEO_DATABASE.items():
        response += f"• {series_info['title']}\n"
        response += f"  Jumlah season: {len(series_info['seasons'])}\n"
        response += f"  Kode: {series_id}\n\n"
    
    response += "Gunakan /search <kode_series> untuk melihat detail."
    await update.message.reply_text(response, parse_mode='Markdown')

async def search_series(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani perintah /search <query>"""
    if not update.message:
        return
    if not context.args:
        await update.message.reply_text("❌ Format: /search <nama_series>\nContoh: /search series_1")
        return
    
    query = " ".join(context.args).lower()
    await process_search_query(update, query)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani pesan teks biasa"""
    if not update.message or not update.message.text:
        return
    user_message = update.message.text.lower()
    
    # Deteksi pola "nama_series season X" atau "nama_series sX"
    if "season" in user_message or " s" in user_message:
        await process_search_query(update, user_message)
    else:
        # Cari series berdasarkan nama
        await process_search_query(update, user_message)

async def process_search_query(update: Update, query: str):
    """Memproses pencarian video berdasarkan query"""
    if not update.message:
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
        await update.message.reply_text("❌ Series tidak ditemukan. Gunakan /list untuk melihat semua series.")
        return
    
    if len(found_series) > 1:
        # Tampilkan pilihan jika banyak series cocok
        response = "🔍 Ditemukan beberapa series:\n\n"
        for i, (series_id, series_info) in enumerate(found_series, 1):
            response += f"{i}. {series_info['title']}\n"
        response += "\nSilakan spesifik pencarian Anda."
        await update.message.reply_text(response, parse_mode='Markdown')
        return
    
    # Tampilkan detail series yang ditemukan
    series_id, series_info = found_series[0]
    await display_series_details(update, series_id, series_info, query)

async def display_series_details(update: Update, series_id: str, series_info: dict, original_query: str):
    """Menampilkan detail series dan season tertentu jika diminta"""
    if not update.message:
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
        await update.message.reply_text(response, parse_mode='Markdown')
    
    # Jika tidak, tampilkan semua season
    else:
        response = f"🎬 {title}\n\n"
        response += f"📊 Total Season: {len(seasons)}\n\n"
        
        for season_num, videos in seasons.items():
            response += f"Season {season_num}:\n"
            for i, video_title in enumerate(videos[:3], 1):  # Tampilkan 3 video pertama
                response += f"  {i}. {video_title}\n"
            if len(videos) > 3:
                response += f"  ... dan {len(videos)-3} video lainnya\n"
            response += f"  📌 Gunakan: {title.lower()} season {season_num}\n\n"
        
        response += "🔍 Contoh pencarian:\n"
        response += f"• {title.lower()} season 1\n"
        response += f"• {title.lower()} s2\n"
        response += f"• {series_id} season 3"
        
        await update.message.reply_text(response, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menangani perintah /help"""
    if not update.message:
        return
    help_text = """
🤖 BANTUAN BOT PENCARI VIDEO

Perintah Tersedia:
/start - Memulai bot
/list - Lihat semua series video
/search <nama> - Cari series tertentu
/help - Tampilkan pesan bantuan ini

Cara Mencari Video:
1. Lihat daftar series: /list
2. Cari season tertentu: Tutorial Python season 2
3. Atau gunakan kode: series_1 s3

Format Pencarian:
- [nama series] season [angka]
- [nama series] s[angka]
- [kode series] season [angka]

Contoh: Tutorial Python Dasar season 1
    """
    await update.message.reply_text(help_text, parse_mode='Markdown')

# ==============================
# 3. FUNGSI UTAMA
# ==============================
def main():
    """Menjalankan bot"""
    # Ganti TOKEN_BOT_ANDA dengan token dari BotFather
    TOKEN = "7648074277:AAFiw-QEKsu5BwtA1vHlUMzuhL2NQU9h5rs"
    
    # Buat application
    application = Application.builder().token(TOKEN).build()
    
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