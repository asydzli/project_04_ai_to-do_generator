import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY tidak ditemukan pada file .env")
    st.stop()

client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="AI To-Do Generator",
    page_icon="✅",
    layout="centered"
)

st.title("✅ AI To-Do Generator")
st.write("Buat daftar tugas otomatis menggunakan Google Gemini AI.")

goal = st.text_input(
    "Apa target yang ingin dicapai?",
    placeholder="Contoh: Belajar Python"
)

duration = st.selectbox(
    "Estimasi Waktu",
    [
        "1 Hari",
        "3 Hari",
        "7 Hari",
        "14 Hari",
        "30 Hari"
    ]
)

if st.button("✨ Buat To-Do List"):

    if goal.strip() == "":
        st.warning("Masukkan target terlebih dahulu.")
    else:

        prompt = f"""
Buatkan daftar tugas berdasarkan informasi berikut.

Target:
{goal}

Estimasi waktu:
{duration}

Gunakan bahasa Indonesia.

Buat dalam bentuk checklist sederhana yang mudah dipahami.
"""

        with st.spinner("Sedang membuat daftar tugas..."):

            try:

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                st.subheader("Daftar Tugas")

                st.success(response.text)

            except Exception as e:

                st.error(f"Terjadi kesalahan:\n{e}")