import os

import streamlit as st
from dotenv import load_dotenv
from google import genai


MODEL_NAME = "gemini-2.5-flash"


def load_api_key() -> str | None:
    """Membaca API key Gemini dari file .env atau environment variable."""
    load_dotenv()
    return os.getenv("GEMINI_API_KEY")


def build_prompt(goal: str, duration: str, difficulty: str, context: str) -> str:
    """Menyusun prompt agar Gemini membuat daftar tugas yang praktis."""
    return f"""
Anda adalah productivity coach untuk programmer pemula.

Buat to-do list berdasarkan detail berikut:
- Target: {goal}
- Estimasi waktu: {duration}
- Tingkat kesulitan: {difficulty}
- Konteks tambahan: {context or "Tidak ada"}

Aturan output:
- Gunakan bahasa Indonesia.
- Buat checklist yang bisa langsung dikerjakan.
- Kelompokkan tugas per hari atau per fase.
- Beri prioritas High, Medium, atau Low untuk setiap tugas.
- Sertakan tips singkat agar target lebih mudah diselesaikan.
"""


def generate_todo_list(api_key: str, prompt: str) -> str:
    """Mengirim prompt ke Gemini dan mengembalikan to-do list."""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )
    return response.text or ""


def main() -> None:
    st.set_page_config(
        page_title="AI To-Do Generator",
        page_icon="AI",
        layout="centered",
    )

    st.title("AI To-Do Generator")
    st.caption("Ubah target besar menjadi checklist tugas yang jelas.")

    api_key = load_api_key()
    if not api_key:
        st.error("GEMINI_API_KEY belum ditemukan. Buat file .env dari .env.example.")
        st.stop()

    with st.sidebar:
        st.header("Pengaturan")
        duration = st.selectbox("Estimasi waktu", ["1 Hari", "3 Hari", "7 Hari", "14 Hari", "30 Hari"])
        difficulty = st.selectbox("Tingkat kesulitan", ["Pemula", "Intermediate", "Menantang"])
        st.info("Model: gemini-2.5-flash")

    with st.form("todo_form"):
        goal = st.text_input(
            "Target yang ingin dicapai",
            placeholder="Contoh: Membuat portfolio website dengan Streamlit",
        )
        context = st.text_area(
            "Konteks tambahan (opsional)",
            height=140,
            placeholder="Contoh: Saya bisa belajar 1 jam per hari dan sudah paham Python dasar.",
        )
        submitted = st.form_submit_button("Buat To-Do List")

    if submitted:
        clean_goal = goal.strip()
        clean_context = context.strip()

        if not clean_goal:
            st.warning("Masukkan target terlebih dahulu.")
            st.stop()

        if len(clean_goal) < 5:
            st.warning("Target terlalu pendek. Jelaskan minimal 5 karakter.")
            st.stop()

        prompt = build_prompt(clean_goal, duration, difficulty, clean_context)

        with st.spinner("Gemini sedang membuat to-do list..."):
            try:
                result = generate_todo_list(api_key, prompt)
            except Exception as error:
                st.error(f"Terjadi error saat menghubungi Gemini: {error}")
                st.stop()

        if not result.strip():
            st.warning("Gemini tidak mengembalikan to-do list. Coba lagi.")
            st.stop()

        st.subheader("To-Do List")
        st.markdown(result)


if __name__ == "__main__":
    main()
