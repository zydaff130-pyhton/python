import streamlit as st

# Fungsi untuk mencari luas persegi
def luas_persegi(sisi):
    """Menghitung luas persegi dari panjang sisinya."""
    luas = sisi * sisi
    return luas

# --- Tampilan Aplikasi Streamlit ---

# Judul aplikasi
st.title("📐 Penghitung Luas Persegi")

# Input nilai sisi persegi
# Menambahkan slider atau input numerik untuk sisi
sisi = st.number_input(
    'Masukkan panjang sisi persegi:',
    min_value=1,  # Nilai minimum sisi
    value=5,      # Nilai default
    step=1        # Langkah penambahan
)

# Tombol untuk menghitung
if st.button('Hitung Luas'):
    # Hitung luas
    hasil_luas = luas_persegi(sisi)
    
    # Tampilkan hasil
    st.success(f"Luas persegi dengan sisi **{sisi}** adalah **{hasil_luas}**.")
    
    # Opsional: Tampilkan proses perhitungan
    st.markdown("### Detail Perhitungan")
    st.code(f"Luas = sisi × sisi = {sisi} × {sisi} = {hasil_luas}")

# Catatan atau informasi tambahan
st.caption("Aplikasi sederhana menggunakan Streamlit.")