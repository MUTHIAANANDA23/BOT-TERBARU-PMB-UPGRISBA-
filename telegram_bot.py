from telegram.ext import Updater
from telegram.ext import CommandHandler
from telegram.ext import MessageHandler
from telegram.ext import Filters
from groq import Groq

TOKEN = "8674214268:AAGv697t2x1QL2MM6ZZwAE1mWHxdN0sA45M"
GROQ_API_KEY = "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"

faq = {

    "biaya": "Biaya semester 1 Rp 5.300.000",

    "beasiswa": "Tersedia KIP-K",

    "jadwal": "Gelombang 1 Januari-April"
}

def start(update, context):

    update.message.reply_text(
        "Selamat datang di Chatbot PMB UPGRISBA"
    )

def balas(update, context):

    user_text = update.message.text

    konteks_faq = """Kamu adalah asisten AI ramah untuk PMB (Penerimaan Mahasiswa Baru) UPGRISBA Program Studi S1 Sains Data.
Tugasmu adalah menjawab pertanyaan pengguna secara ringkas, ramah, dan dalam bahasa Indonesia berdasarkan informasi di bawah ini.

INFORMASI PMB:
"""
    for key, value in faq.items():
        konteks_faq += f"{value}\n"

    try:
        client = Groq(api_key=GROQ_API_KEY)
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": konteks_faq},
                {"role": "user", "content": user_text}
            ],
            temperature=0.3,
            max_tokens=1024,
        )
        jawaban = completion.choices[0].message.content
    except Exception as e:
        jawaban = f"Mohon maaf, terjadi kesalahan sistem AI: {e}"

    update.message.reply_text(jawaban)

updater = Updater(
    TOKEN,
    use_context=True
)

dp = updater.dispatcher

dp.add_handler(
    CommandHandler("start", start)
)

dp.add_handler(
    MessageHandler(
        Filters.text,
        balas
    )
)

updater.start_polling()

print("Bot Telegram Aktif...")

updater.idle()