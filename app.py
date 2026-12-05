import streamlit as st
import secrets
import string

st.set_page_config(
    page_title="SecurePass | Password Generator",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 SecurePass")
st.subheader("Random Password Generator")
st.write("Buat kata sandi acak dengan pilihan tingkat keamanan sesuai kebutuhan.")

st.divider()

# Pilihan tingkat keamanan
level = st.selectbox(
    "Pilih tingkat keamanan",
    ["Rendah", "Sedang", "Tinggi"]
)

# Pengaturan otomatis berdasarkan tingkat keamanan
settings = {
    "Rendah": {"length": 8, "upper": False, "digits": True, "symbols": False},
    "Sedang": {"length": 12, "upper": True, "digits": True, "symbols": False},
    "Tinggi": {"length": 16, "upper": True, "digits": True, "symbols": True},
}

default = settings[level]

st.markdown("### Pengaturan kata sandi")

length = st.slider(
    "Panjang kata sandi",
    min_value=6,
    max_value=32,
    value=default["length"]
)

use_lower = st.checkbox("Gunakan huruf kecil (a-z)", value=True)
use_upper = st.checkbox("Gunakan huruf besar (A-Z)", value=default["upper"])
use_digits = st.checkbox("Gunakan angka (0-9)", value=default["digits"])
use_symbols = st.checkbox("Gunakan simbol (!@#$% dan lainnya)", value=default["symbols"])

def generate_password(password_length, character_groups):
    """Membuat kata sandi dengan minimal satu karakter dari setiap kelompok."""
    if not character_groups:
        return None

    if password_length < len(character_groups):
        return None

    password_chars = [secrets.choice(group) for group in character_groups]
    all_chars = "".join(character_groups)

    for _ in range(password_length - len(password_chars)):
        password_chars.append(secrets.choice(all_chars))

    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)

def assess_strength(password):
    """Memberikan penilaian sederhana berdasarkan panjang dan variasi karakter."""
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(c.islower() for c in password) and any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "Rendah", "🟠"
    elif score <= 4:
        return "Sedang", "🟡"
    return "Tinggi", "🟢"

if "password" not in st.session_state:
    st.session_state.password = ""

if st.button("🎲 Buat Kata Sandi", type="primary", use_container_width=True):
    groups = []

    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append(string.punctuation)

    if not groups:
        st.session_state.password = ""
        st.error("Pilih minimal satu jenis karakter.")
    elif length < len(groups):
        st.session_state.password = ""
        st.error("Panjang kata sandi terlalu pendek untuk jumlah jenis karakter yang dipilih.")
    else:
        st.session_state.password = generate_password(length, groups)

if st.session_state.password:
    st.divider()
    st.markdown("### Hasil kata sandi")

    st.code(st.session_state.password, language=None)

    strength, symbol = assess_strength(st.session_state.password)
    st.markdown(f"**Tingkat kekuatan:** {symbol} {strength}")
    st.caption("Gunakan kata sandi yang berbeda untuk setiap akun dan simpan dengan aman.")

st.divider()
st.caption("SecurePass • Dibuat menggunakan Python dan Streamlit")
