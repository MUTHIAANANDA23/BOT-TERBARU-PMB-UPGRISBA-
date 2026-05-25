# =========================================
# IMPORT
# =========================================
import streamlit as st
from PIL import Image
from groq import Groq

# =========================================
# KONFIGURASI HALAMAN
# =========================================
st.set_page_config(
    page_title="PMB UPGRISBA - Sains Data",
    page_icon="🎓",
    layout="wide"
)

# =========================================
# API KEY GROQ
# =========================================
api_key = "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"

# =========================================
# CSS CUSTOM
# =========================================
st.markdown("""
<style>

/* =========================================
BACKGROUND
========================================= */
.stApp {
    background:
    linear-gradient(
        rgba(255,255,255,0.80),
        rgba(255,255,255,0.80)
    ),
    url("https://images.unsplash.com/photo-1506744038136-46273834b3fb");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* =========================================
HIDE DEFAULT STREAMLIT
========================================= */
header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

/* =========================================
LAYOUT
========================================= */
.block-container {
    padding-top: 0.5rem;
    padding-bottom: 0rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

[data-testid="stVerticalBlock"] {
    gap: 0.5rem;
}

hr {
    display: none;
}

/* =========================================
JUDUL
========================================= */
.title-text {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
    color: #0f172a;
    margin-bottom: 0px;
}

.sub-text {
    text-align: center;
    font-size: 24px;
    color: #2563eb;
    margin-bottom: 15px;
    font-weight: bold;
}

/* =========================================
CARD
========================================= */
.card {

    background: rgba(255,255,255,0.60);

    padding: 12px;

    border-radius: 18px;

    margin-bottom: 10px;

    backdrop-filter: blur(4px);

    box-shadow: none;

    border: none;
}

/* =========================================
TEXT
========================================= */
h1,h2,h3,h4,h5,h6,
p,span,label,div {
    color: black !important;
}

/* =========================================
BUTTON
========================================= */
.stButton > button {

    width: 100%;
    height: 50px;

    border: none;
    border-radius: 15px;

    font-size: 15px;
    font-weight: bold;

    color: white;

    background: linear-gradient(
        90deg,
        #2563eb,
        #60a5fa
    );

    transition: all 0.25s ease;

    cursor: pointer;
}

/* HOVER */
.stButton > button:hover {

    background: linear-gradient(
        90deg,
        #1d4ed8,
        #2563eb
    );

    transform: scale(1.02);

    box-shadow: 0px 5px 15px rgba(37,99,235,0.35);
}

/* KLIK */
.stButton > button:active {

    background: linear-gradient(
        90deg,
        #172554,
        #1e3a8a
    );

    transform: scale(0.96);
}

/* =========================================
LINK BUTTON
========================================= */
.stLinkButton a {

    border-radius: 15px !important;

    font-weight: bold !important;

    transition: 0.25s !important;
}

.stLinkButton a:hover {
    transform: scale(1.02);
}

/* =========================================
CHAT INPUT
========================================= */
.stChatInput input {

    border-radius: 18px !important;

    border: 2px solid #2563eb !important;

    background-color: rgba(255,255,255,0.95) !important;

    color: black !important;

    padding: 12px !important;
}

/* =========================================
CHAT MESSAGE
========================================= */
[data-testid="stChatMessage"] {

    background: rgba(255,255,255,0.65);

    border-radius: 16px;

    padding: 10px;

    margin-bottom: 8px;

    border: none;

    box-shadow: none;
}

/* =========================================
IMAGE
========================================= */
img {
    border-radius: 18px;
}

/* =========================================
SCROLLBAR
========================================= */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #dbeafe;
}

::-webkit-scrollbar-thumb {
    background: #3b82f6;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #2563eb;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# HEADER
# =========================================
st.markdown("""
<div class="title-text">
🎓 CHATBOT PMB UPGRISBA
</div>

<div class="sub-text">
Program Studi S1 Sains Data
</div>
""", unsafe_allow_html=True)

# =========================================
# FAQ
# =========================================
faq = {

"profil lulusan": """
🎓 PROFIL LULUSAN

1. Artificial Intelligence Engineer
2. Data Scientist
3. Business Intelligence Analyst
4. Data Engineer
5. Data Consultant
6. Big Data Engineer
""",

"keahlian": """
🧠 KEAHLIAN LULUSAN

• Artificial Intelligence
• Programmer
• Konsultan Data
""",

"visi": """
🎯 VISI

Menjadi Program Studi unggul
di bidang Sains Data dan AI
yang inovatif dan kompetitif
tingkat nasional tahun 2051.
""",

"misi": """
📚 MISI

1. Pendidikan berbasis AI
2. Penelitian inovatif
3. Pengabdian masyarakat
4. Kerjasama akademik dan industri
""",

"fasilitas": """
🏢 FASILITAS

• Laboratorium Big Data
• Smart Classroom
• Laboratorium Komputer
• WiFi Kampus
• Perpustakaan
• Ruang Mahasiswa
""",

"biaya": """
💰 BIAYA KULIAH

Semester 1:
Rp 5.300.000

Semester 2 - 8:
Rp 2.950.000

SPP dapat dicicil 4x.
""",

"ukt": """
💰 UKT

Semester 1:
Rp 5.300.000

Semester 2 - 8:
Rp 2.950.000
""",

"beasiswa": """
🎓 BEASISWA

1. KIP-K
2. Jalur Prestasi
3. Jalur Roadshow
4. Jalur Mahasiswa Undangan
5. Jalur Rekomendasi Wali Nagari
""",

"jadwal": """
📅 JADWAL PENDAFTARAN

Gelombang 1:
Januari - April 2026

Gelombang 2:
April - September 2026
""",

"pendaftaran": """
📝 PENDAFTARAN

Daftar melalui:
https://pmb.upgrisba.ac.id
""",

"syarat": """
📄 SYARAT PENDAFTARAN

1. Fotokopi ijazah/legalisir
2. Fotokopi rapor
3. Pas foto 3x4
4. Fotokopi KK dan KTP
""",

"akreditasi": """
🏆 AKREDITASI

Program Studi S1 Sains Data
Terakreditasi Baik.
""",

"alamat": """
📍 ALAMAT KAMPUS

Universitas PGRI Sumatera Barat
Jl. Gunung Pangilun
Padang
""",

"kontak": """
📞 KONTAK ADMIN

👨‍💼 Zulfanetti
📱 081363387278

👨‍💼 Satrio
📱 082389238003
""",

"website": """
🌐 WEBSITE

PMB:
https://pmb.upgrisba.ac.id

Sains Data:
https://sainsdata.upgrisba.ac.id
"""
}

# =========================================
# BROSUR
# =========================================
st.markdown('<div class="card">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    try:
        brosur1 = Image.open("assets/brosur1.png")
        st.image(
            brosur1,
            use_container_width=True
        )
    except Exception as e:
        st.error(f"brosur1.png error: {e}")

with col2:
    try:
        brosur2 = Image.open("assets/brosur2.png")
        st.image(
            brosur2,
            use_container_width=True
        )
    except Exception as e:
        st.error(f"brosur2.png error: {e}")

st.markdown('</div>', unsafe_allow_html=True)

# =========================================
# LINK PENTING
# =========================================
st.markdown('<div class="card">', unsafe_allow_html=True)

st.header("🌐 Link Penting")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.link_button(
        "📝 Daftar PMB",
        "https://pmb.upgrisba.ac.id"
    )

with col2:
    st.link_button(
        "🌍 Website Prodi",
        "https://sainsdata.upgrisba.ac.id"
    )

with col3:
    st.link_button(
        "📲 Zulfanetti",
        "https://wa.me/6281363387278"
    )

with col4:
    st.link_button(
        "📲 Satrio",
        "https://wa.me/6282389238003"
    )

with col5:
    st.link_button(
        "🤖 Telegram Bot",
        "https://t.me/Pmbmuthiaanandaupgrisba_bot"
    )

st.markdown('</div>', unsafe_allow_html=True)

# =========================================
# PERTANYAAN CEPAT
# =========================================
st.markdown('<div class="card">', unsafe_allow_html=True)

st.header("❓ Pertanyaan Populer")

pertanyaan = [
    "Profil Lulusan",
    "Keahlian",
    "Visi",
    "Misi",
    "Fasilitas",
    "Biaya Kuliah",
    "UKT",
    "Beasiswa",
    "Jadwal Pendaftaran",
    "Pendaftaran",
    "Syarat Pendaftaran",
    "Akreditasi",
    "Alamat Kampus",
    "Kontak",
    "Website"
]

cols = st.columns(3)

selected_question = None

for i, item in enumerate(pertanyaan):
    with cols[i % 3]:
        if st.button(item):
            selected_question = item.lower()

st.markdown('</div>', unsafe_allow_html=True)

# =========================================
# CHATBOT
# =========================================
st.markdown('<div class="card">', unsafe_allow_html=True)

st.header("💬 Chat PMB")

if "messages" not in st.session_state:
    st.session_state.messages = []

# tampilkan chat lama
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# =========================================
# RESPON PERTANYAAN CEPAT
# =========================================
if selected_question:

    jawaban = "Informasi belum tersedia."

    for key in faq:
        if key in selected_question:
            jawaban = faq[key]

    with st.chat_message("assistant"):
        st.markdown(jawaban)

# =========================================
# INPUT USER
# =========================================
if prompt := st.chat_input("Tanyakan tentang PMB..."):

    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    ditemukan = False

    for key in faq:

        if key in prompt.lower():

            jawaban = faq[key]

            with st.chat_message("assistant"):
                st.markdown(jawaban)

            st.session_state.messages.append({
                "role": "assistant",
                "content": jawaban
            })

            ditemukan = True
            break

    # =========================================
    # GROQ AI
    # =========================================
    if not ditemukan:

        try:

            konteks = """
Kamu adalah chatbot resmi PMB UPGRISBA
Program Studi S1 Sains Data.

Jawab:
- singkat
- jelas
- ramah
- bahasa Indonesia
"""

            client = Groq(api_key=api_key)

            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "system",
                        "content": konteks
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=1024
            )

            jawaban_ai = completion.choices[0].message.content

            with st.chat_message("assistant"):
                st.markdown(jawaban_ai)

            st.session_state.messages.append({
                "role": "assistant",
                "content": jawaban_ai
            })

        except Exception as e:
            st.error(f"Error Groq: {e}")

st.markdown('</div>', unsafe_allow_html=True)