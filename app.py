import streamlit as st
import plotly.graph_objects as go
import numpy as np

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Modul Bangun Ruang Kelas 9 SMP", 
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- DESAIN TAMPILAN CUSTOM (CSS) ---
style_css = """
<style>
    .stApp {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
    }
    .stApp p, .stApp li, .stApp span, .stApp label {
        color: #212529 !important;
    }
    h1 {
        color: #0d6efd !important;
        font-family: 'Segoe UI', sans-serif;
        font-weight: 700;
    }
    h2, h3 {
        color: #495057 !important;
        font-family: 'Segoe UI', sans-serif;
    }
    .smp-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 6px solid #0d6efd;
        margin-bottom: 20px;
    }
</style>
"""
st.markdown(style_css, unsafe_allow_html=True)

# --- SIDEBAR NAVIGASI ---
sidebar_html = """
<div style='text-align: center;'>
    <h2 style='margin-bottom: 0;'>📐 Lab Bangun Ruang</h2>
    <p style='color: #6c757d; font-size: 14px;'>Kurikulum Merdeka / K-13 Kelas 9 SMP</p>
</div>
"""
st.sidebar.markdown(sidebar_html, unsafe_allow_html=True)

pilihan_menu = st.sidebar.selectbox(
    "Pilih Menu Pembelajaran:", 
    [
        "Beranda Analisis", 
        "Capaian & Alur (CP & ATP)", 
        "Analisis Kubus", 
        "Analisis Balok", 
        "Analisis Prisma Segitiga",
        "Analisis Limas Segi Empat",
        "Analisis Tabung & Kerucut",
        "Analisis Bola",
        "Analisis Perubahan Ukuran",
        "Proyeksi Jaring-Jaring"
    ]
)

# --- FUNGSI KERANGKA 3D KUBUS & BALOK ---
def get_wireframe_data(x, y, z):
    lines_idx = [
        0,1, 1,2, 2,3, 3,0, 
        4,5, 5,6, 6,7, 7,4, 
        0,4, 1,5, 2,6, 3,7  
    ]
    x_lines, y_lines, z_lines = [], [], []
    for i in range(0, len(lines_idx), 2):
        p1, p2 = lines_idx[i], lines_idx[i+1]
        x_lines.extend([x[p1], x[p2], None])
        y_lines.extend([y[p1], y[p2], None])
        z_lines.extend([z[p1], z[p2], None])
    return x_lines, y_lines, z_lines

# --- FUNGSI PERTANYAAN PEMANTIK REPRESENTASI MATEMATIS ---
def tampilkan_pemantik_representasi(key_prefix, pemantik_visual, soal_cerita, kunci_jawaban, pembahasan_lengkap):
    st.markdown("---")
    st.markdown("### 🧠 Tantangan Representasi Matematis")
    st.markdown(
        """
        <div class="smp-card" style="border-left: 6px solid #6f42c1;">
            <h4 style="margin-top: 0; color: #6f42c1;">🎯 Tujuan: Translasi Visual ↔ Verbal ↔ Simbolik</h4>
            <p style="margin-bottom: 0;">Gunakan visualisasi 3D dan kalkulator di atas untuk mengamati pola, lalu selesaikan tantangan berikut untuk melatih kemampuan representasi matematismu!</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_p1, col_p2 = st.columns([1, 1])

    with col_p1:
        st.info(f"**1. Pemantik Observasi Visual → Verbal:**\n\n{pemantik_visual}")
        jawaban_observasi = st.text_area(
            "Tuliskan hasil pengamatanmu dengan bahasamu sendiri:",
            key=f"{key_prefix}_obs",
            height=100,
            placeholder="Contoh: Jika ukuran diperbesar, maka bentuk jaring-jaring dan perbandingan luasnya akan..."
        )
        if st.button("Simpan Catatan Pengamatan", key=f"{key_prefix}_btn_obs"):
            if jawaban_observasi.strip():
                st.success("✅ Catatan pengamatanmu tersimpan! Bandingkan dengan konsep pada pembahasan.")
            else:
                st.warning("⚠️ Tuliskan hasil pengamatanmu terlebih dahulu.")

    with col_p2:
        st.warning(f"**2. Tantangan Kontekstual (Verbal → Simbolik):**\n\n{soal_cerita}")
        jawaban_angka = st.number_input(
            "Masukkan jawaban akhir (angka saja, 2 desimal jika perlu):",
            value=0.0,
            step=0.1,
            key=f"{key_prefix}_num"
        )
        if st.button("Periksa Jawaban & Lihat Representasi", key=f"{key_prefix}_btn_cek"):
            if abs(jawaban_angka - kunci_jawaban) <= 0.1:
                st.success(f"🎉 Tepat sekali! Jawabanmu ({jawaban_angka}) benar.")
            else:
                st.error(f"❌ Kurang tepat (Jawabanmu: {jawaban_angka}). Coba cek kembali pemodelan simboliknya di bawah ini:")
            
            with st.expander("📖 Pembahasan & Pemodelan Representasi", expanded=True):
                st.markdown(pembahasan_lengkap)

# --- BERANDA ---
if pilihan_menu == "Beranda Analisis":
    col_text, col_img = st.columns([3, 2])
    with col_text:
        st.title("Modul Interaktif Bangun Ruang 🖥️")
        st.markdown("<p style='font-style: italic; color: #6c757d; margin-top: -15px;'>Mata Pelajaran Matematika SMP Kelas 9 (Fase D)</p>", unsafe_allow_html=True)
        st.markdown("### Selamat Datang di Lab-Go 😉")
        st.markdown("Aplikasi pembelajaran interaktif lengkap untuk memahami unsur, jaring-jaring, luas permukaan, volume, hingga analisis perubahan ukuran bangun ruang sisi datar dan sisi lengkung.")
        st.info("👉 Silakan pilih menu di sidebar sebelah kiri untuk mulai mengeksplorasi.")
    with col_img:
        st.write("")
        try:
            st.image("images (4).jpg", use_container_width=True, caption="Media Belajar Matematika SMP")
        except Exception:
            pass
    st.markdown("---")
    st.markdown("<p style='text-align: center; color: #6c757d; font-size: 13px;'>© 2026 Modul Matematika Kelas 9 SMP | Dibuat oleh Mochammad Rifqi Al Khadziq</p>", unsafe_allow_html=True)

# --- CAPAIAN & ALUR TUJUAN (CP & ATP) ---
elif pilihan_menu == "Capaian & Alur (CP & ATP)":
    st.title("🎯 Capaian Pembelajaran & Alur Tujuan Pembelajaran")
    st.markdown("Berikut adalah landasan kurikulum yang digunakan dalam pengembangan modul interaktif ini.")
    
    st.markdown("""
    <div class="smp-card">
        <h3>📌 Capaian Pembelajaran (CP) - Elemen Geometri (Fase D)</h3>
        <p>Peserta didik dapat menjelaskan cara untuk menentukan luas permukaan dan volume bangun ruang (prisma, tabung, limas, kerucut, dan bola) serta dapat menyelesaikan masalah kontekstual yang berkaitan. Peserta didik juga dapat menjelaskan pengaruh perubahan secara proporsional dari bangun ruang terhadap ukuran panjang, luas, dan/atau volume.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🗺️ Alur Tujuan Pembelajaran (ATP)")
    
    tab1, tab2, tab3, tab4 = st.tabs(["1️⃣ Sisi Datar", "2️⃣ Luas & Volume Sisi Datar", "3️⃣ Sisi Lengkung", "4️⃣ Analisis Perubahan"])
    
    with tab1:
        st.markdown("#### Mengenal Bangun Ruang Sisi Datar")
        st.markdown("* Mengidentifikasi unsur-unsur kubus, balok, prisma, dan limas (titik sudut, rusuk, sisi, diagonal bidang, dan bidang diagonal).")
        st.markdown("* Membuat jaring-jaring kubus, balok, prisma, dan limas.")
        
    with tab2:
        st.markdown("#### Menghitung Luas Permukaan dan Volume Bangun Ruang Sisi Datar")
        st.markdown("* Menurunkan rumus luas permukaan kubus, balok, prisma, dan limas.")
        st.markdown("* Menghitung luas permukaan gabungan atau bangun ruang sisi datar tunggal.")
        st.markdown("* Menurunkan rumus volume kubus, balok, prisma, dan limas.")
        st.markdown("* Menghitung volume bangun ruang sisi datar.")
        
    with tab3:
        st.markdown("#### Mengenal Bangun Ruang Sisi Lengkung")
        st.markdown("* Mengidentifikasi unsur-unsur tabung, kerucut, dan bola.")
        st.markdown("* Membuat jaring-jaring tabung dan kerucut.")
        st.markdown("* Menghitung luas permukaan dan volume tabung, kerucut, serta bola.")
        
    with tab4:
        st.markdown("#### Analisis Perubahan Ukuran")
        st.markdown("* Menjelaskan pengaruh perubahan ukuran panjang (skala) terhadap luas permukaan dan volume bangun ruang.")

# --- KUBUS ---
elif pilihan_menu == "Analisis Kubus":
    st.title("🧊 Eksplorasi Kubus")
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("""
        <div class="smp-card">
            <h3>📋 Karakteristik & Unsur Kubus</h3>
            <ul>
                <li><b>Sisi:</b> 6 buah persegi kongruen.</li>
                <li><b>Rusuk:</b> 12 rusuk sama panjang.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        st.latex(r"Volume \ (V) = s^3")
        st.latex(r"Luas \ Permukaan \ (L_p) = 6 \times s^2")
        
        sisi = st.number_input("Masukkan Panjang Sisi Kubus (s):", min_value=1, value=5, step=1, format="%d")
        volume = sisi ** 3
        luas_permukaan = 6 * (sisi ** 2)
        
        with st.expander("1️⃣ Langkah Menghitung Volume", expanded=True):
            st.markdown("* **Rumus:** $V = s \\times s \\times s$")
            st.markdown(f"* **Penyelesaian:** $V = {sisi} \\times {sisi} \\times {sisi}$")
            st.markdown(f"* **Hasil Akhir:** {volume} satuan kubik")
            
        with st.expander("2️⃣ Langkah Menghitung Luas Permukaan", expanded=True):
            st.markdown("* **Rumus:** $L_p = 6 \\times (s \\times s)$")
            st.markdown(f"* **Penyelesaian:** $L_p = 6 \\times ({sisi} \\times {sisi}) = 6 \\times {sisi**2}$")
            st.markdown(f"* **Hasil Akhir:** {luas_permukaan} satuan persegi")

    with col2:
        st.markdown("### 🌐 Visualisasi 3D Kubus")
        s = float(sisi)
        x = [0, s, s, 0, 0, s, s, 0]
        y = [0, 0, s, s, 0, 0, s, s]
        z = [0, 0, 0, 0, s, s, s, s]
        xl, yl, zl = get_wireframe_data(x, y, z)
        fig = go.Figure()
        fig.add_trace(go.Mesh3d(x=x, y=y, z=z, i=[7, 0, 0, 0, 4, 4, 2, 6, 4, 0, 3, 7], j=[3, 4, 1, 2, 5, 6, 5, 2, 0, 1, 6, 3], k=[0, 7, 2, 3, 6, 7, 1, 1, 5, 5, 7, 2], opacity=0.20, color='#0d6efd', flatshading=True))
        fig.add_trace(go.Scatter3d(x=xl, y=yl, z=zl, mode='lines', line=dict(color='#343a40', width=4)))
        fig.update_layout(scene=dict(xaxis=dict(range=[-1, s+2]), yaxis=dict(range=[-1, s+2]), zaxis=dict(range=[-1, s+2])), margin=dict(l=0, r=0, b=0, t=0))
        st.plotly_chart(fig, use_container_width=True)

    tampilkan_pemantik_representasi(
        key_prefix="kubus",
        pemantik_visual="Ubah nilai sisi kubus ($s$) dari 2 menjadi 4 pada input di atas. Amati model 3D dan perubahan hasilnya: bagaimana perbandingan pertambahan **Luas Permukaan** dengan pertambahan **Volume**? Jelaskan mengapa keduanya tidak naik dengan kelipatan yang sama!",
        soal_cerita="Sebuah kotak kado berbentuk kubus tanpa tutup akan dilapisi kertas kado di seluruh bagian luarnya. Jika panjang rusuk kotak tersebut adalah **10 cm**, berapa **cm²** luas minimal kertas kado yang dibutuhkan?",
        kunci_jawaban=500.0,
        pembahasan_lengkap="""
        * **Representasi Verbal:** Kubus tanpa tutup berarti hanya memiliki **5 sisi** berbentuk persegi (alas + 4 sisi tegak).
        * **Representasi Simbolik:** $L_{tanpa\\_tutup} = 5 \\times s^2$
        * **Penyelesaian:** $5 \\times 10^2 = 5 \\times 100 = \\mathbf{500\\text{ cm}^2}$
        """
    )

# --- BALOK ---
elif pilihan_menu == "Analisis Balok":
    st.title("🧱 Eksplorasi Balok")
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("""
        <div class="smp-card">
            <h3>📋 Karakteristik & Unsur Balok</h3>
            <ul>
                <li><b>Sisi:</b> 6 sisi persegi panjang (3 pasang berhadapan).</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        st.latex(r"Volume \ (V) = p \times l \times t")
        st.latex(r"Luas \ Permukaan \ (L_p) = 2 \times (p \cdot l + p \cdot t + l \cdot t)")
        
        p = st.number_input("Masukkan Panjang (p):", min_value=1, value=6, step=1, format="%d")
        l = st.number_input("Masukkan Lebar (l):", min_value=1, value=4, step=1, format="%d")
        t = st.number_input("Masukkan Tinggi (t):", min_value=1, value=3, step=1, format="%d")
        
        v_balok = p * l * t
        lp_balok = 2 * (p*l + p*t + l*t)
        
        with st.expander("1️⃣ Langkah Menghitung Volume", expanded=True):
            st.markdown("* **Rumus:** $V = p \\times l \\times t$")
            st.markdown(f"* **Penyelesaian:** $V = {p} \\times {l} \\times {t}$")
            st.markdown(f"* **Hasil Akhir:** {v_balok} satuan kubik")
            
        with st.expander("2️⃣ Langkah Menghitung Luas Permukaan", expanded=True):
            st.markdown("* **Rumus:** $L_p = 2 \\times (p\\cdot l + p\\cdot t + l\\cdot t)$")
            st.markdown(f"* **Penyelesaian:** $L_p = 2 \\times (({p}\\times{l}) + ({p}\\times{t}) + ({l}\\times{t}))$")
            st.markdown(f"* **Hasil Akhir:** {lp_balok} satuan persegi")

    with col2:
        st.markdown("### 🌐 Visualisasi 3D Balok")
        pf, lf, tf = float(p), float(l), float(t)
        x = [0, pf, pf, 0, 0, pf, pf, 0]
        y = [0, 0, lf, lf, 0, 0, lf, lf]
        z = [0, 0, 0, 0, tf, tf, tf, tf]
        xl, yl, zl = get_wireframe_data(x, y, z)
        fig = go.Figure()
        fig.add_trace(go.Mesh3d(x=x, y=y, z=z, i=[7, 0, 0, 0, 4, 4, 2, 6, 4, 0, 3, 7], j=[3, 4, 1, 2, 5, 6, 5, 2, 0, 1, 6, 3], k=[0, 7, 2, 3, 6, 7, 1, 1, 5, 5, 7, 2], opacity=0.20, color='#198754', flatshading=True))
        fig.add_trace(go.Scatter3d(x=xl, y=yl, z=zl, mode='lines', line=dict(color='#343a40', width=4)))
        fig.update_layout(scene=dict(xaxis=dict(range=[-1, pf+2]), yaxis=dict(range=[-1, lf+2]), zaxis=dict(range=[-1, tf+2])), margin=dict(l=0, r=0, b=0, t=0))
        st.plotly_chart(fig, use_container_width=True)

    tampilkan_pemantik_representasi(
        key_prefix="balok",
        pemantik_visual="Putar model 3D balok di atas menggunakan kursor. Ada berapa pasang sisi yang memiliki luas sama persis? Tuliskan pasangan sisi tersebut menggunakan istilah **panjang ($p$)**, **lebar ($l$)**, dan **tinggi ($t$)**!",
        soal_cerita="Sebuah akuarium berbentuk balok berukuran panjang **80 cm**, lebar **40 cm**, dan tinggi **50 cm**. Jika akuarium tersebut hanya diisi air sebanyak **$\\frac{3}{4}$ bagian**, berapa **liter** volume air di dalamnya? *(1 liter = 1.000 cm³)*",
        kunci_jawaban=120.0,
        pembahasan_lengkap="""
        * **Representasi Verbal:** Air hanya mengisi $\\frac{3}{4}$ dari kapasitas penuh balok, dan satuan diubah dari $\\text{cm}^3$ ke liter.
        * **Representasi Simbolik:** $V_{air} = \\frac{3}{4} \\times (p \\times l \\times t)$
        * **Penyelesaian:** $\\frac{3}{4} \\times (80 \\times 40 \\times 50) = \\frac{3}{4} \\times 160.000 = 120.000\\text{ cm}^3 = \\mathbf{120\\text{ liter}}$
        """
    )

# --- PRISMA SEGITIGA ---
elif pilihan_menu == "Analisis Prisma Segitiga":
    st.title("⛺ Eksplorasi Prisma Segitiga")
    
    # 1. Bagian Penjelasan & Rumus (Full Width)
    st.markdown("""
    <div class="smp-card">
        <h3>📋 Karakteristik & Unsur Prisma Segitiga</h3>
        <ul>
            <li><b>Alas & Atap:</b> Berbentuk segitiga yang kongruen dan sejajar di sisi depan dan belakang.</li>
            <li><b>Sisi Tegak:</b> Berbentuk 3 buah bidang persegi panjang yang memanjang secara horizontal.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    col_r1, col_r2 = st.columns(2)
    with col_r1:
        st.latex(r"Volume \ (V) = \text{Luas Alas} \times \text{Tinggi Prisma}")
    with col_r2:
        st.latex(r"Luas \ Permukaan \ (L_p) = (2 \times \text{Luas Alas}) + (\text{Keliling Alas} \times \text{Tinggi})")
    
    st.markdown("---")
    
    # 2. Bagian Input & Perhitungan
    col_input, col_solusi = st.columns([1, 1])
    
    with col_input:
        st.markdown("### 🎛️ Masukkan Parameter")
        alas_tri = st.number_input("Panjang Alas Segitiga (a):", min_value=1.0, value=4.0, step=1.0, key="p_alas")
        tinggi_tri = st.number_input("Tinggi Alas Segitiga (t_alas):", min_value=1.0, value=3.0, step=1.0, key="p_talas")
        sisi_miring_alas = st.number_input("Sisi Miring Alas Segitiga:", min_value=1.0, value=5.0, step=1.0, key="p_smiring")
        tinggi_pris = st.number_input("Panjang/Tinggi Prisma (t_prisma):", min_value=1.0, value=8.0, step=1.0, key="p_tpris")
        
        luas_alas = 0.5 * alas_tri * tinggi_tri
        keliling_alas = alas_tri + (2 * sisi_miring_alas)
        v_prisma = luas_alas * tinggi_pris
        lp_prisma = (2 * luas_alas) + (keliling_alas * tinggi_pris)

    with col_solusi:
        st.markdown("### 📝 Langkah Perhitungan")
        with st.expander("1️⃣ Detail Volume", expanded=True):
            st.markdown(f"* **Luas Alas:** $\\frac{{1}}{{2}} \\times {alas_tri} \\times {tinggi_tri} = {luas_alas}$")
            st.markdown(f"* **Volume:** ${luas_alas} \\times {tinggi_pris} = \\mathbf{{{v_prisma:.2f}}}$ satuan kubik")
            
        with st.expander("2️⃣ Detail Luas Permukaan", expanded=True):
            st.markdown(f"* **Keliling Alas:** ${keliling_alas}$")
            st.markdown(f"* **Luas Permukaan:** $(2 \\times {luas_alas}) + ({keliling_alas} \\times {tinggi_pris}) = \\mathbf{{{lp_prisma:.2f}}}$ satuan persegi")

    st.markdown("---")
    
    # 3. Bagian Visualisasi 3D (Orientasi Horizontal Bersih Tanpa Garis Tengah)
    st.markdown("### 🌐 Visualisasi 3D Prisma Segitiga")
    
    half_a = alas_tri / 2.0
    # Segitiga Depan (Y = 0)
    xd_l, yd_l, zd_l = -half_a, 0.0, 0.0          # Kiri bawah depan
    xd_r, yd_r, zd_r = half_a, 0.0, 0.0           # Kanan bawah depan
    xd_t, yd_t, zd_t = 0.0, 0.0, float(tinggi_tri) # Puncak atas depan
    
    # Segitiga Belakang (Y = tinggi_pris)
    yd_back = float(tinggi_pris)
    xb_l, yb_l, zb_l = -half_a, yd_back, 0.0          # Kiri bawah belakang
    xb_r, yb_r, zb_r = half_a, yd_back, 0.0           # Kanan bawah belakang
    xb_t, yb_t, zb_t = 0.0, yd_back, float(tinggi_tri) # Puncak atas belakang
    
    x_pts = [xd_l, xd_r, xd_t, xb_l, xb_r, xb_t]
    y_pts = [yd_l, yd_r, yd_t, yb_l, yb_r, yb_t]
    z_pts = [zd_l, zd_r, zd_t, zb_l, zb_r, zb_t]
    
    fig_pris = go.Figure()
    
    # Mesh transparan prisma
    fig_pris.add_trace(go.Mesh3d(
        x=x_pts, y=y_pts, z=z_pts,
        i=[0, 0, 3, 3, 0, 1],
        j=[1, 2, 4, 5, 3, 2],
        k=[2, 3, 5, 4, 5, 4],
        color='#ffc107', opacity=0.20, flatshading=True
    ))
    
    # 1. Segitiga Depan (Utuh Solid)
    fig_pris.add_trace(go.Scatter3d(
        x=[xd_l, xd_r, xd_t, xd_l],
        y=[yd_l, yd_r, yd_t, yd_l],
        z=[zd_l, zd_r, zd_t, zd_l],
        mode='lines',
        line=dict(color='#212529', width=4),
        showlegend=False
    ))
    
    # 2. Rusuk Penghubung Samping yang Terlihat (Kiri-Atas dan Kanan-Atas)
    fig_pris.add_trace(go.Scatter3d(
        x=[xd_l, xb_l], y=[yd_l, yb_l], z=[zd_l, zb_l],
        mode='lines', line=dict(color='#212529', width=4), showlegend=False
    ))
    fig_pris.add_trace(go.Scatter3d(
        x=[xd_r, xb_r], y=[yd_r, yb_r], z=[zd_r, zb_r],
        mode='lines', line=dict(color='#212529', width=4), showlegend=False
    ))
    fig_pris.add_trace(go.Scatter3d(
        x=[xd_t, xb_t], y=[yd_t, yb_t], z=[zd_t, zb_t],
        mode='lines', line=dict(color='#212529', width=4), showlegend=False
    ))
    
    # 3. Sisi Belakang Atas & Kanan Belakang yang Terlihat
    fig_pris.add_trace(go.Scatter3d(
        x=[xb_l, xb_t, xb_r],
        y=[yb_l, yb_t, yb_r],
        z=[zb_l, zb_t, zb_r],
        mode='lines',
        line=dict(color='#212529', width=4),
        showlegend=False
    ))
    
    # 4. Rusuk Bawah Belakang (Tersembunyi -> Garis Putus-Putus)
    fig_pris.add_trace(go.Scatter3d(
        x=[xb_l, xb_r],
        y=[yb_l, yb_r],
        z=[zb_l, zb_r],
        mode='lines',
        line=dict(color='#6c757d', width=4, dash='dash'),
        name='Rusuk Belakang'
    ))
    
    fig_pris.update_layout(
        scene=dict(
            xaxis=dict(range=[-half_a-2, half_a+2], title='X'),
            yaxis=dict(range=[-1, tinggi_pris+2], title='Y (Panjang)'),
            zaxis=dict(range=[-1, tinggi_tri+2], title='Z (Tinggi)')
        ), 
        margin=dict(l=0, r=0, b=0, t=0),
        height=500
    )
    st.plotly_chart(fig_pris, use_container_width=True)

    tampilkan_pemantik_representasi(
        key_prefix="prisma",
        pemantik_visual="Perhatikan orientasi model 3D prisma segitiga di atas yang posisinya rebah (horizontal). Banyak siswa keliru menganggap tinggi prisma adalah tinggi segitiga ($t_{alas}$). Bagaimana caramu membedakan mana yang merupakan **alas prisma** dan mana yang merupakan **tinggi prisma** pada gambar 3D tersebut?",
        soal_cerita="Sebuah tenda pramuka berbentuk prisma segitiga memiliki alas segitiga siku-siku dengan panjang alas **3 m** dan tinggi segitiga **2 m**. Jika panjang tenda tersebut adalah **4 m**, berapa **m³** volume ruang di dalam tenda?",
        kunci_jawaban=12.0,
        pembahasan_lengkap="""
        * **Representasi Visual → Simbolik:** Dua sisi segitiga yang kongruen dan sejajar (depan-belakang) berperan sebagai **alas prisma**, sedangkan panjang tenda berperan sebagai **tinggi prisma ($t_p$)**.
        * **Rumus:** $V = (\\frac{1}{2} \\times a \\times t_{alas}) \\times t_p$
        * **Penyelesaian:** $(\\frac{1}{2} \\times 3 \\times 2) \\times 4 = 3 \\times 4 = \\mathbf{12\\text{ m}^3}$
        """
    )

# --- LIMAS SEGI EMPAT ---
elif pilihan_menu == "Analisis Limas Segi Empat":
    st.title("📐 Eksplorasi Limas Segi Empat")
    
    # 1. Bagian Penjelasan & Rumus (Full Width)
    st.markdown("""
    <div class="smp-card">
        <h3>📋 Karakteristik Limas Segi Empat</h3>
        <ul>
            <li><b>Alas:</b> Berbentuk persegi / persegi panjang.</li>
            <li><b>Sisi Tegak:</b> Berbentuk segitiga yang bertemu di satu titik puncak.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    col_r1, col_r2 = st.columns(2)
    with col_r1:
        st.latex(r"Volume \ (V) = \frac{1}{3} \times \text{Luas Alas} \times \text{Tinggi}")
    with col_r2:
        st.latex(r"Luas \ Permukaan = \text{Luas Alas} + \text{Jumlah Luas Sisi Tegak}")
    
    st.markdown("---")
    
    # 2. Bagian Input & Perhitungan
    col_input, col_solusi = st.columns([1, 1])
    
    with col_input:
        st.markdown("### 🎛️ Masukkan Parameter")
        s_alas = st.number_input("Sisi Alas Persegi (s):", min_value=1.0, value=4.0, step=1.0, key="l_salas")
        t_limas = st.number_input("Tinggi Limas (t):", min_value=1.0, value=6.0, step=1.0, key="l_tlimas")
        
        luas_alas = s_alas ** 2
        v_limas = (1/3) * luas_alas * t_limas
        sisi_tegak_t = np.sqrt((s_alas / 2)**2 + t_limas**2)
        luas_sisi_tegak = 4 * (0.5 * s_alas * sisi_tegak_t)
        lp_limas = luas_alas + luas_sisi_tegak

    with col_solusi:
        st.markdown("### 📝 Langkah Perhitungan")
        with st.expander("1️⃣ Detail Volume", expanded=True):
            st.markdown(f"* **Luas Alas:** ${s_alas} \\times {s_alas} = {luas_alas}$")
            st.markdown(f"* **Volume:** $\\frac{{1}}{{3}} \\times {luas_alas} \\times {t_limas} = \\mathbf{{{v_limas:.2f}}}$ satuan kubik")
            
        with st.expander("2️⃣ Detail Luas Permukaan", expanded=True):
            st.markdown(f"* **Tinggi Sisi Tegak ($t_s$):** $\\sqrt{{({s_alas}/2)^2 + {t_limas}^2}} = {sisi_tegak_t:.2f}$")
            st.markdown(f"* **Luas Permukaan:** ${luas_alas} + (4 \\times \\frac{{1}}{{2}} \\times {s_alas} \\times {sisi_tegak_t:.2f}) = \\mathbf{{{lp_limas:.2f}}}$")

    st.markdown("---")
    
    # 3. Bagian Visualisasi 3D (Full Width di Bawah)
    st.markdown("### 🌐 Visualisasi 3D Limas Segi Empat")
    sf = float(s_alas)
    tf = float(t_limas)
    
    x_limas = [0.0, sf, sf, 0.0, sf/2]
    y_limas = [0.0, 0.0, sf, sf, sf/2]
    z_limas = [0.0, 0.0, 0.0, 0.0, tf]
    
    fig_limas = go.Figure()
    fig_limas.add_trace(go.Mesh3d(
        x=x_limas, y=y_limas, z=z_limas,
        i=[0, 0, 0, 1],
        j=[1, 2, 4, 2],
        k=[2, 3, 4, 4],
        color='#ffc107', opacity=0.20, flatshading=True
    ))
    fig_limas.add_trace(go.Scatter3d(
        x=[0, sf, sf, sf/2, sf, 0, sf/2],
        y=[0, 0, sf, sf/2, sf, sf, sf/2],
        z=[0, 0, 0, tf, 0, 0, tf],
        mode='lines',
        line=dict(color='#212529', width=4),
        name='Rusuk Solid'
    ))
    fig_limas.add_trace(go.Scatter3d(
        x=[0, 0, 0, sf/2],
        y=[0, sf, 0, sf/2],
        z=[0, 0, 0, tf],
        mode='lines',
        line=dict(color='#6c757d', width=4, dash='dash'),
        name='Rusuk Belakang'
    ))
    fig_limas.update_layout(
        scene=dict(
            xaxis=dict(range=[-1, sf+1], title='X'),
            yaxis=dict(range=[-1, sf+1], title='Y'),
            zaxis=dict(range=[-1, tf+1], title='Z')
        ), 
        margin=dict(l=0, r=0, b=0, t=0),
        height=500
    )
    st.plotly_chart(fig_limas, use_container_width=True)

    tampilkan_pemantik_representasi(
        key_prefix="limas",
        pemantik_visual="Lihat bagian perhitungan **Tinggi Sisi Tegak ($t_s$)** pada panel solusi di atas. Mengapa untuk mencari luas permukaan limas kita harus menghitung $t_s$ terlebih dahulu dan tidak boleh langsung memakai tinggi limas ($t$)? Gambarkan/jelaskan segitiga siku-siku yang terbentuk di dalam limas!",
        soal_cerita="Atap sebuah gazebo berbentuk limas segi empat beraturan dengan panjang sisi alas **6 m** dan tinggi limas **4 m**. Berapa **m²** luas permukaan atap (hanya bagian sisi tegaknya saja tanpa alas) yang harus ditutup genteng?",
        kunci_jawaban=60.0,
        pembahasan_lengkap="""
        * **Representasi Visual (Teorema Pythagoras):** Tinggi limas ($t = 4$), setengah sisi alas ($\\frac{6}{2} = 3$), dan tinggi sisi tegak ($t_s$) membentuk segitiga siku-siku.
        * **Representasi Simbolik:** $t_s = \\sqrt{3^2 + 4^2} = \\sqrt{25} = 5\\text{ m}$
        * **Luas 4 Sisi Tegak:** $4 \\times (\\frac{1}{2} \\times 6 \\times 5) = 4 \\times 15 = \\mathbf{60\\text{ m}^2}$
        """
    )
    
# --- TABUNG & KERUCUT ---
elif pilihan_menu == "Analisis Tabung & Kerucut":
    st.title("🥫 Eksplorasi Tabung & Kerucut (Sisi Lengkung)")
    pilih_sisi_lengkung = st.radio("Pilih Bangun:", ["Tabung", "Kerucut"], horizontal=True)
    
    if pilih_sisi_lengkung == "Tabung":
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Tabung (Cylinder)")
            st.latex(r"V = \pi \times r^2 \times t")
            st.latex(r"L_p = 2 \times \pi \times r \times (r + t)")
            
            r_tab = st.number_input("Jari-jari (r):", min_value=1.0, value=7.0, step=1.0)
            t_tab = st.number_input("Tinggi Tabung (t):", min_value=1.0, value=10.0, step=1.0)
            
            v_tab = np.pi * (r_tab**2) * t_tab
            lp_tab = 2 * np.pi * r_tab * (r_tab + t_tab)
            
            with st.expander("1️⃣ Langkah Menghitung Volume Tabung", expanded=True):
                st.markdown("* **Rumus:** $V = \\pi \\times r^2 \\times t$")
                st.markdown(f"* **Penyelesaian:** $V = \\frac{{22}}{{7}} \\times {r_tab}^2 \\times {t_tab}$")
                st.markdown(f"* **Hasil Akhir:** {v_tab:.2f} satuan kubik")
                
            with st.expander("2️⃣ Langkah Menghitung Luas Permukaan Tabung", expanded=True):
                st.markdown("* **Rumus:** $L_p = 2 \\times \\pi \\times r \\times (r + t)$")
                st.markdown(f"* **Penyelesaian:** $L_p = 2 \\times \\frac{{22}}{{7}} \\times {r_tab} \\times ({r_tab} + {t_tab})$")
                st.markdown(f"* **Hasil Akhir:** {lp_tab:.2f} satuan persegi")
                
        with col2:
            st.markdown("### 🌐 Visualisasi 3D Tabung")
            rf = float(r_tab)
            tf_tab = float(t_tab)
            
            # Membuat permukaan tabung
            theta = np.linspace(0, 2 * np.pi, 50)
            z_vals = np.linspace(0, tf_tab, 30)
            Theta, Z_vals = np.meshgrid(theta, z_vals)
            X_cyl = rf * np.cos(Theta)
            Y_cyl = rf * np.sin(Theta)
            
            fig_tab = go.Figure()
            # Bodi tabung transparan
            fig_tab.add_trace(go.Surface(x=X_cyl, y=Y_cyl, z=Z_vals, colorscale='Blues', opacity=0.3, showscale=False))
            
            # Tutup atas dan alas bawah lingkaran
            x_circle = rf * np.cos(theta)
            y_circle = rf * np.sin(theta)
            
            # Alas bawah (z=0)
            fig_tab.add_trace(go.Scatter3d(x=x_circle, y=y_circle, z=np.zeros_like(theta), mode='lines', line=dict(color='#0d6efd', width=4)))
            # Tutup atas (z=tf_tab)
            fig_tab.add_trace(go.Scatter3d(x=x_circle, y=y_circle, z=np.full_like(theta, tf_tab), mode='lines', line=dict(color='#0d6efd', width=4)))
            
            # Garis pelukis tepi kiri dan kanan
            fig_tab.add_trace(go.Scatter3d(x=[-rf, -rf], y=[0, 0], z=[0, tf_tab], mode='lines', line=dict(color='#0d6efd', width=4)))
            fig_tab.add_trace(go.Scatter3d(x=[rf, rf], y=[0, 0], z=[0, tf_tab], mode='lines', line=dict(color='#0d6efd', width=4)))
            
            fig_tab.update_layout(
                scene=dict(
                    xaxis=dict(range=[-rf-2, rf+2], title='X'),
                    yaxis=dict(range=[-rf-2, rf+2], title='Y'),
                    zaxis=dict(range=[-1, tf_tab+2], title='Z')
                ),
                margin=dict(l=0, r=0, b=0, t=0)
            )
            st.plotly_chart(fig_tab, use_container_width=True)

        tampilkan_pemantik_representasi(
            key_prefix="tabung",
            pemantik_visual="Jika selimut tabung pada model 3D di atas dibentangkan menjadi bangun datar persegi panjang, sisi mana pada persegi panjang tersebut yang panjangnya sama dengan **keliling lingkaran alas**?",
            soal_cerita="Sebuah kaleng susu berbentuk tabung memiliki jari-jari **7 cm** dan tinggi **10 cm**. Jika seluruh sisi lengkung (selimut) kaleng akan ditempeli label merek, berapa **cm²** luas kertas label yang dibutuhkan? *(Gunakan $\\pi = \\frac{22}{7}$)*",
            kunci_jawaban=440.0,
            pembahasan_lengkap="""
            * **Representasi Verbal → Visual:** Label hanya menutupi selimut tabung (tanpa tutup dan alas), yang bentuknya adalah persegi panjang dengan panjang $2\\pi r$ dan lebar $t$.
            * **Representasi Simbolik:** $L_{selimut} = 2 \\times \\pi \\times r \\times t$
            * **Penyelesaian:** $2 \\times \\frac{22}{7} \\times 7 \\times 10 = 44 \\times 10 = \\mathbf{440\\text{ cm}^2}$
            """
        )
            
    else:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### Kerucut (Cone)")
            st.latex(r"V = \frac{1}{3} \times \pi \times r^2 \times t")
            st.latex(r"L_p = \pi \times r \times (r + s)")
            
            r_ker = st.number_input("Jari-jari Alas (r):", min_value=1.0, value=3.0, step=1.0)
            t_ker = st.number_input("Tinggi Kerucut (t):", min_value=1.0, value=4.0, step=1.0)
            
            s_pelukis = np.sqrt(r_ker**2 + t_ker**2)
            v_ker = (1/3) * np.pi * (r_ker**2) * t_ker
            lp_ker = np.pi * r_ker * (r_ker + s_pelukis)
            
            with st.expander("1️⃣ Langkah Menghitung Volume Kerucut", expanded=True):
                st.markdown("* **Rumus:** $V = \\frac{1}{3} \\times \\pi \\times r^2 \\times t$")
                st.markdown(f"* **Penyelesaian:** $V = \\frac{{1}}{{3}} \\times \\pi \\times {r_ker}^2 \\times {t_ker}$")
                st.markdown(f"* **Hasil Akhir:** {v_ker:.2f} satuan kubik")
                
            with st.expander("2️⃣ Langkah Menghitung Luas Permukaan Kerucut", expanded=True):
                st.markdown("* **Rumus:** $L_p = \\pi \\times r \\times (r + s)$")
                st.markdown(f"* **Cari Garis Pelukis ($s$):** $\\sqrt{{r^2 + t^2}} = \\sqrt{{{r_ker}^2 + {t_ker}^2}} = {s_pelukis:.2f}$")
                st.markdown(f"* **Penyelesaian:** $L_p = \\pi \\times {r_ker} \\times ({r_ker} + {s_pelukis:.2f})$")
                st.markdown(f"* **Hasil Akhir:** {lp_ker:.2f} satuan persegi")
                
        with col2:
            st.markdown("### 🌐 Visualisasi 3D Kerucut (Garis Putus-Putus Tinggi & Jari-jari)")
            rf_k = float(r_ker)
            tf_k = float(t_ker)
            
            # Permukaan kerucut
            theta = np.linspace(0, 2 * np.pi, 50)
            h_vals = np.linspace(0, tf_k, 30)
            Theta_k, H_vals = np.meshgrid(theta, h_vals)
            R_scaled = rf_k * (1 - H_vals / tf_k)
            X_cone = R_scaled * np.cos(Theta_k)
            Y_cone = R_scaled * np.sin(Theta_k)
            Z_cone = H_vals
            
            fig_ker = go.Figure()
            fig_ker.add_trace(go.Surface(x=X_cone, y=Y_cone, z=Z_cone, colorscale='Oranges', opacity=0.3, showscale=False))
            
            # Alas lingkaran bawah (z=0)
            x_circ = rf_k * np.cos(theta)
            y_circ = rf_k * np.sin(theta)
            fig_ker.add_trace(go.Scatter3d(x=x_circ, y=y_circ, z=np.zeros_like(theta), mode='lines', line=dict(color='#fd7e14', width=4)))
            
            # Garis pelukis luar (solid) dari alas ke puncak (0,0,tf_k)
            fig_ker.add_trace(go.Scatter3d(x=[-rf_k, 0], y=[0, 0], z=[0, tf_k], mode='lines', line=dict(color='#fd7e14', width=4)))
            fig_ker.add_trace(go.Scatter3d(x=[rf_k, 0], y=[0, 0], z=[0, tf_k], mode='lines', line=dict(color='#fd7e14', width=4)))
            
            # Garis tinggi (sumbu vertikal dari pusat alas ke puncak) dan jari-jari alas dengan garis putus-putus (dash)
            fig_ker.add_trace(go.Scatter3d(
                x=[0, 0], y=[0, 0], z=[0, tf_k],
                mode='lines',
                line=dict(color='#6f42c1', width=4, dash='dash'),
                name='Tinggi Kerucut (t)'
            ))
            fig_ker.add_trace(go.Scatter3d(
                x=[0, rf_k], y=[0, 0], z=[0, 0],
                mode='lines',
                line=dict(color='#6f42c1', width=4, dash='dash'),
                name='Jari-jari (r)'
            ))
            
            fig_ker.update_layout(
                scene=dict(
                    xaxis=dict(range=[-rf_k-2, rf_k+2], title='X'),
                    yaxis=dict(range=[-rf_k-2, rf_k+2], title='Y'),
                    zaxis=dict(range=[-1, tf_k+2], title='Z')
                ),
                margin=dict(l=0, r=0, b=0, t=0)
            )
            st.plotly_chart(fig_ker, use_container_width=True)

        tampilkan_pemantik_representasi(
            key_prefix="kerucut",
            pemantik_visual="Perhatikan garis putus-putus ungu ($t$ dan $r$) serta garis miring oranye ($s$) pada model 3D kerucut. Jika jari-jari ($r$) tetap namun tinggi ($t$) diperbesar dua kali lipat, apakah panjang garis pelukis ($s$) juga ikut menjadi dua kali lipat? Buktikan dengan mencoba angkanya!",
            soal_cerita="Sebuah topi ulang tahun berbentuk kerucut tanpa alas memiliki jari-jari **7 cm** dan garis pelukis **25 cm**. Berapa **cm²** luas karton minimal untuk membuat topi tersebut? *(Gunakan $\\pi = \\frac{22}{7}$)*",
            kunci_jawaban=550.0,
            pembahasan_lengkap="""
            * **Representasi Verbal:** Topi kerucut tidak memiliki alas lingkaran, sehingga yang dihitung hanya **luas selimut kerucut**.
            * **Representasi Simbolik:** $L_{selimut} = \\pi \\times r \\times s$
            * **Penyelesaian:** $\\frac{22}{7} \\times 7 \\times 25 = 22 \\times 25 = \\mathbf{550\\text{ cm}^2}$
            """
        )

# --- BOLA ---
elif pilihan_menu == "Analisis Bola":
    st.title("⚽ Eksplorasi Bola")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="smp-card">
            <h3>📋 Karakteristik Bola</h3>
            <ul>
                <li>Hanya memiliki 1 buah sisi melengkung tertutup.</li>
                <li>Tidak memiliki titik sudut dan rusuk.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        st.latex(r"V = \frac{4}{3} \times \pi \times r^3")
        st.latex(r"L_p = 4 \times \pi \times r^2")
        
        r_bol = st.number_input("Jari-jari Bola (r):", min_value=1.0, value=7.0, step=1.0)
        v_bol = (4/3) * np.pi * (r_bol**3)
        lp_bol = 4 * np.pi * (r_bol**2)
        
        with st.expander("1️⃣ Langkah Menghitung Volume Bola", expanded=True):
            st.markdown("* **Rumus:** $V = \\frac{4}{3} \\times \\pi \\times r^3$")
            st.markdown(f"* **Penyelesaian:** $V = \\frac{{4}}{{3}} \\times \\pi \\times {r_bol}^3$")
            st.markdown(f"* **Hasil Akhir:** {v_bol:.2f} satuan kubik")
            
        with st.expander("2️⃣ Langkah Menghitung Luas Permukaan Bola", expanded=True):
            st.markdown("* **Rumus:** $L_p = 4 \\times \\pi \\times r^2$")
            st.markdown(f"* **Penyelesaian:** $L_p = 4 \\times \\pi \\times {r_bol}^2$")
            st.markdown(f"* **Hasil Akhir:** {lp_bol:.2f} satuan persegi")

    with col2:
        st.markdown("### 🌐 Visualisasi 3D Bola")
        u = np.linspace(0, 2 * np.pi, 30)
        v = np.linspace(0, np.pi, 30)
        x_b = r_bol * np.outer(np.cos(u), np.sin(v))
        y_b = r_bol * np.outer(np.sin(u), np.sin(v))
        z_b = r_bol * np.outer(np.ones(np.size(u)), np.cos(v))
        fig = go.Figure(data=[go.Surface(x=x_b, y=y_b, z=z_b, colorscale='Blues')])
        fig.update_layout(scene=dict(xaxis=dict(range=[-10, 10]), yaxis=dict(range=[-10, 10]), zaxis=dict(range=[-10, 10])), margin=dict(l=0, r=0, b=0, t=0))
        st.plotly_chart(fig, use_container_width=True)

    tampilkan_pemantik_representasi(
        key_prefix="bola",
        pemantik_visual="Amati rumus luas permukaan bola ($4\\pi r^2$). Jika kamu memiliki sebuah lingkaran yang jari-jarinya sama persis dengan jari-jari bola, berapa banyak lingkaran yang dibutuhkan untuk menutupi seluruh kulit bola tersebut?",
        soal_cerita="Sebuah kubah masjid berbentuk **setengah bola pejal** memiliki jari-jari **7 m**. Jika bagian luar kubah akan dicat, berapa **m²** luas permukaan lengkung kubah yang dicat? *(Gunakan $\\pi = \\frac{22}{7}$)*",
        kunci_jawaban=308.0,
        pembahasan_lengkap="""
        * **Representasi Verbal:** Hanya bagian luar setengah bola yang dicat (bagian alas bawah kubah tidak ikut dicat).
        * **Representasi Simbolik:** $L_{\\frac{1}{2}bola} = \\frac{1}{2} \\times (4 \\times \\pi \\times r^2) = 2 \\times \\pi \\times r^2$
        * **Penyelesaian:** $2 \\times \\frac{22}{7} \\times 7^2 = 2 \\times 22 \\times 7 = \\mathbf{308\\text{ m}^2}$
        """
    )

# --- ANALISIS PERUBAHAN UKURAN ---
elif pilihan_menu == "Analisis Perubahan Ukuran":
    st.title("📈 Analisis Pengaruh Perubahan Skala/Ukuran")
    st.markdown("Sesuai CP Fase D: Menjelaskan pengaruh perubahan secara proporsional dari bangun ruang terhadap ukuran panjang, luas, dan/atau volume.")
    
    skala = st.slider("Pilih Faktor Skala Perubahan (k):", min_value=1.0, max_value=5.0, value=2.0, step=0.5)
    
    st.markdown(f"""
    <div class="smp-card">
        <h3>🔍 Aturan Perubahan Skala (Faktor Skala = {skala})</h3>
        <ul>
            <li><b>Panjang/Rusuk/Jari-jari:</b> Berubah sebesar &times; {skala} (k = {skala})</li>
            <li><b>Luas Permukaan:</b> Berubah sebesar &times; {skala**2} (k² = {skala**2})</li>
            <li><b>Volume:</b> Berubah sebesar &times; {skala**3:.1f} (k³ = {skala**3:.1f})</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"#### 💡 Contoh Kasus pada Kubus (Skala = {skala}):")
    s_awal = 3
    v_awal = s_awal**3
    lp_awal = 6 * (s_awal**2)
    
    s_akhir = s_awal * skala
    v_akhir = s_akhir**3
    lp_akhir = 6 * (s_akhir**2)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**Sebelum Skala (s = {s_awal}):**")
        st.write(f"- Luas Permukaan: {lp_awal}")
        st.write(f"- Volume: {v_awal}")
    with col2:
        st.markdown(f"**Sesudah Diperbesar (s = {s_akhir}):**")
        st.write(f"- Luas Permukaan: {lp_akhir} (Naik {skala**2} kali)")
        st.write(f"- Volume: {v_akhir} (Naik {skala**3:.1f} kali)")

# --- PROYEKSI JARING-JARING ---
elif pilihan_menu == "Proyeksi Jaring-Jaring":
    st.title("📦 Proyeksi Berbagai Variasi Jaring-Jaring")
    st.markdown("Pilih jenis bangun ruang dan variasi pola jaring-jaring dua dimensi.")
    
    pilihan_bangun = st.selectbox(
        "Pilih Bangun Ruang:", 
        [
            "Jaring-Jaring Kubus", 
            "Jaring-Jaring Balok", 
            "Jaring-Jaring Prisma Segitiga", 
            "Jaring-Jaring Limas Segi Empat", 
            "Jaring-Jaring Tabung", 
            "Jaring-Jaring Kerucut"
        ]
    )
    
    fig_net = go.Figure()
    
    if "Kubus" in pilihan_bangun:
        variasi_kubus = st.selectbox(
            "Pilih Variasi Pola Jaring-Jaring Kubus:",
            [
                "Variasi 1 (Pola Salib / Cross)", 
                "Variasi 2 (Pola Huruf L / Tangga)", 
                "Variasi 3 (Pola Zig-Zag Samping)", 
                "Variasi 4 (Pola Geser Berjajar)"
            ]
        )
        
        if variasi_kubus == "Variasi 1 (Pola Salib / Cross)":
            shapes_list = [
                dict(type="rect", x0=1, y0=1, x1=2, y1=2, line=dict(color="blue", width=2), fillcolor="#a3cfbb", opacity=0.8),
                dict(type="rect", x0=1, y0=0, x1=2, y1=1, line=dict(color="blue", width=2), fillcolor="#a3cfbb", opacity=0.8),
                dict(type="rect", x0=1, y0=2, x1=2, y1=3, line=dict(color="blue", width=2), fillcolor="#a3cfbb", opacity=0.8),
                dict(type="rect", x0=1, y0=3, x1=2, y1=4, line=dict(color="blue", width=2), fillcolor="#a3cfbb", opacity=0.8),
                dict(type="rect", x0=0, y0=1, x1=1, y1=2, line=dict(color="blue", width=2), fillcolor="#a3cfbb", opacity=0.8),
                dict(type="rect", x0=2, y0=1, x1=3, y1=2, line=dict(color="blue", width=2), fillcolor="#a3cfbb", opacity=0.8),
            ]
        elif variasi_kubus == "Variasi 2 (Pola Huruf L / Tangga)":
            shapes_list = [
                dict(type="rect", x0=0, y0=0, x1=1, y1=1, line=dict(color="blue", width=2), fillcolor="#9ec5fe", opacity=0.8),
                dict(type="rect", x0=1, y0=0, x1=2, y1=1, line=dict(color="blue", width=2), fillcolor="#9ec5fe", opacity=0.8),
                dict(type="rect", x0=2, y0=0, x1=3, y1=1, line=dict(color="blue", width=2), fillcolor="#9ec5fe", opacity=0.8),
                dict(type="rect", x0=2, y0=1, x1=3, y1=2, line=dict(color="blue", width=2), fillcolor="#9ec5fe", opacity=0.8),
                dict(type="rect", x0=2, y0=2, x1=3, y1=3, line=dict(color="blue", width=2), fillcolor="#9ec5fe", opacity=0.8),
                dict(type="rect", x0=3, y0=1, x1=4, y1=2, line=dict(color="blue", width=2), fillcolor="#9ec5fe", opacity=0.8),
            ]
        elif variasi_kubus == "Variasi 3 (Pola Zig-Zag Samping)":
            shapes_list = [
                dict(type="rect", x0=0, y0=2, x1=1, y1=3, line=dict(color="blue", width=2), fillcolor="#f1aeb5", opacity=0.8),
                dict(type="rect", x0=0, y0=1, x1=1, y1=2, line=dict(color="blue", width=2), fillcolor="#f1aeb5", opacity=0.8),
                dict(type="rect", x0=1, y0=1, x1=2, y1=2, line=dict(color="blue", width=2), fillcolor="#f1aeb5", opacity=0.8),
                dict(type="rect", x0=2, y0=1, x1=3, y1=2, line=dict(color="blue", width=2), fillcolor="#f1aeb5", opacity=0.8),
                dict(type="rect", x0=2, y0=0, x1=3, y1=1, line=dict(color="blue", width=2), fillcolor="#f1aeb5", opacity=0.8),
                dict(type="rect", x0=3, y0=0, x1=4, y1=1, line=dict(color="blue", width=2), fillcolor="#f1aeb5", opacity=0.8),
            ]
        else:
            shapes_list = [
                dict(type="rect", x0=0, y0=0, x1=1, y1=1, line=dict(color="blue", width=2), fillcolor="#ffe69c", opacity=0.8),
                dict(type="rect", x0=1, y0=0, x1=2, y1=1, line=dict(color="blue", width=2), fillcolor="#ffe69c", opacity=0.8),
                dict(type="rect", x0=2, y0=0, x1=3, y1=1, line=dict(color="blue", width=2), fillcolor="#ffe69c", opacity=0.8),
                dict(type="rect", x0=1, y0=1, x1=2, y1=2, line=dict(color="blue", width=2), fillcolor="#ffe69c", opacity=0.8),
                dict(type="rect", x0=2, y0=1, x1=3, y1=2, line=dict(color="blue", width=2), fillcolor="#ffe69c", opacity=0.8),
                dict(type="rect", x0=3, y0=1, x1=4, y1=2, line=dict(color="blue", width=2), fillcolor="#ffe69c", opacity=0.8),
            ]
            
        fig_net.update_layout(
            title=f"Proyeksi 2D - {variasi_kubus}",
            xaxis=dict(range=[-1, 5], showgrid=True, zeroline=False, scaleanchor="y", scaleratio=1),
            yaxis=dict(range=[-1, 5], showgrid=True, zeroline=False),
            width=500, height=500,
            shapes=shapes_list
        )
        st.plotly_chart(fig_net, use_container_width=True)
        
    elif "Balok" in pilihan_bangun:
        variasi_balok = st.selectbox(
            "Pilih Variasi Pola Jaring-Jaring Balok:",
            [
                "Variasi 1 (Pola Salib Panjang)", 
                "Variasi 2 (Pola T-Shape / Terpusat)"
            ]
        )
        
        if variasi_balok == "Variasi 1 (Pola Salib Panjang)":
            shapes_balok = [
                dict(type="rect", x0=1, y0=1.5, x1=3, y1=3, line=dict(color="green", width=2), fillcolor="#d1e7dd", opacity=0.8), 
                dict(type="rect", x0=1, y0=0, x1=3, y1=1.5, line=dict(color="green", width=2), fillcolor="#d1e7dd", opacity=0.8), 
                dict(type="rect", x0=1, y0=3, x1=3, y1=4.5, line=dict(color="green", width=2), fillcolor="#d1e7dd", opacity=0.8), 
                dict(type="rect", x0=1, y0=4.5, x1=3, y1=6, line=dict(color="green", width=2), fillcolor="#d1e7dd", opacity=0.8), 
                dict(type="rect", x0=0, y0=1.5, x1=1, y1=3, line=dict(color="green", width=2), fillcolor="#d1e7dd", opacity=0.8), 
                dict(type="rect", x0=3, y0=1.5, x1=4, y1=3, line=dict(color="green", width=2), fillcolor="#d1e7dd", opacity=0.8), 
            ]
            x_range, y_range = [-1, 5], [-1, 7]
        else:
            shapes_balok = [
                dict(type="rect", x0=1, y0=1.5, x1=3, y1=3, line=dict(color="green", width=2), fillcolor="#cfe2ff", opacity=0.8), 
                dict(type="rect", x0=1, y0=0, x1=3, y1=1.5, line=dict(color="green", width=2), fillcolor="#cfe2ff", opacity=0.8), 
                dict(type="rect", x0=1, y0=3, x1=3, y1=4.5, line=dict(color="green", width=2), fillcolor="#cfe2ff", opacity=0.8), 
                dict(type="rect", x0=3, y0=1.5, x1=5, y1=3, line=dict(color="green", width=2), fillcolor="#cfe2ff", opacity=0.8), 
                dict(type="rect", x0=5, y0=1.5, x1=7, y1=3, line=dict(color="green", width=2), fillcolor="#cfe2ff", opacity=0.8), 
                dict(type="rect", x0=-1, y0=1.5, x1=1, y1=3, line=dict(color="green", width=2), fillcolor="#cfe2ff", opacity=0.8), 
            ]
            x_range, y_range = [-2, 8], [-1, 5]
            
        fig_net.update_layout(
            title=f"Proyeksi 2D - {variasi_balok}",
            xaxis=dict(range=x_range, showgrid=True, zeroline=False),
            yaxis=dict(range=y_range, showgrid=True, zeroline=False),
            width=550, height=500,
            shapes=shapes_balok
        )
        st.plotly_chart(fig_net, use_container_width=True)

    elif "Prisma Segitiga" in pilihan_bangun:
        st.markdown("Berikut adalah proyeksi jaring-jaring **Prisma Segitiga**, terdiri dari 3 persegi panjang berdampingan sebagai selimut tegak serta 2 segitiga pada sisi atas dan bawah persegi panjang tengah.")
        shapes_prisma = [
            dict(type="rect", x0=0, y0=0, x1=2, y1=3, line=dict(color="#fd7e14", width=2), fillcolor="#ffe8d6", opacity=0.8),
            dict(type="rect", x0=2, y0=0, x1=4, y1=3, line=dict(color="#fd7e14", width=2), fillcolor="#ffe8d6", opacity=0.8),
            dict(type="rect", x0=4, y0=0, x1=6, y1=3, line=dict(color="#fd7e14", width=2), fillcolor="#ffe8d6", opacity=0.8),
            dict(type="path", path="M 2 3 L 3 4.5 L 4 3 Z", line=dict(color="#fd7e14", width=2), fillcolor="#ffc785", opacity=0.8),
            dict(type="path", path="M 2 0 L 3 -1.5 L 4 0 Z", line=dict(color="#fd7e14", width=2), fillcolor="#ffc785", opacity=0.8),
        ]
        fig_net.update_layout(
            title="Proyeksi 2D - Jaring-Jaring Prisma Segitiga",
            xaxis=dict(range=[-1, 7], showgrid=True, zeroline=False),
            yaxis=dict(range=[-2.5, 5.5], showgrid=True, zeroline=False),
            width=500, height=500,
            shapes=shapes_prisma
        )
        st.plotly_chart(fig_net, use_container_width=True)

    elif "Limas Segi Empat" in pilihan_bangun:
        st.markdown("Berikut adalah proyeksi jaring-jaring **Limas Segi Empat**, terdiri dari 1 persegi di bagian tengah sebagai alas dan 4 segitiga sama kaki di setiap sisi luarnya.")
        shapes_limas = [
            dict(type="rect", x0=1, y0=1, x1=3, y1=3, line=dict(color="#d63384", width=2), fillcolor="#f8d7da", opacity=0.8),
            dict(type="path", path="M 1 3 L 3 3 L 2 5.5 Z", line=dict(color="#d63384", width=2), fillcolor="#f5c2c7", opacity=0.8),
            dict(type="path", path="M 1 1 L 3 1 L 2 -1.5 Z", line=dict(color="#d63384", width=2), fillcolor="#f5c2c7", opacity=0.8),
            dict(type="path", path="M 1 1 L 1 3 L -1.5 2 Z", line=dict(color="#d63384", width=2), fillcolor="#f5c2c7", opacity=0.8),
            dict(type="path", path="M 3 1 L 3 3 L 5.5 2 Z", line=dict(color="#d63384", width=2), fillcolor="#f5c2c7", opacity=0.8),
        ]
        fig_net.update_layout(
            title="Proyeksi 2D - Jaring-Jaring Limas Segi Empat",
            xaxis=dict(range=[-2.5, 6.5], showgrid=True, zeroline=False),
            yaxis=dict(range=[-2.5, 6.5], showgrid=True, zeroline=False),
            width=500, height=500,
            shapes=shapes_limas
        )
        st.plotly_chart(fig_net, use_container_width=True)

    elif "Tabung" in pilihan_bangun:
        st.markdown("Berikut adalah proyeksi jaring-jaring **Tabung**, yang terdiri dari 1 buah persegi panjang besar sebagai selimut tabung serta 2 buah lingkaran sebagai tutup dan alas.")
        shapes_tabung = [
            dict(type="rect", x0=0, y0=0, x1=6, y1=3, line=dict(color="#0dcaf0", width=2), fillcolor="#cff4fc", opacity=0.8),
            dict(type="circle", x0=1.5, y0=3, x1=3.5, y1=4.5, line=dict(color="#0dcaf0", width=2), fillcolor="#9eeaf9", opacity=0.8),
            dict(type="circle", x0=1.5, y0=-1.5, x1=3.5, y1=0, line=dict(color="#0dcaf0", width=2), fillcolor="#9eeaf9", opacity=0.8),
        ]
        fig_net.update_layout(
            title="Proyeksi 2D - Jaring-Jaring Tabung",
            xaxis=dict(range=[-1, 7], showgrid=True, zeroline=False),
            yaxis=dict(range=[-2, 5.5], showgrid=True, zeroline=False),
            width=500, height=500,
            shapes=shapes_tabung
        )
        st.plotly_chart(fig_net, use_container_width=True)

    else:
        st.markdown("Berikut adalah proyeksi jaring-jaring **Kerucut** (terdiri dari juring selimut besar menghadap ke atas dan lingkaran alas tepat di bawahnya, menyerupai pola peraga kertas).")
        shapes_kerucut = [
            dict(
                type="path", 
                path="M 0 4 L -3 0 Q 0 -0.5 3 0 Z", 
                line=dict(color="#0d6efd", width=2), 
                fillcolor="#0dcaf0", 
                opacity=0.5
            ),
            dict(
                type="circle", 
                x0=-1.1, 
                y0=-2.3, 
                x1=1.1, 
                y1=-0.1, 
                line=dict(color="#0d6efd", width=2), 
                fillcolor="#0dcaf0", 
                opacity=0.6
            )
        ]
        fig_net.update_layout(
            title="Proyeksi 2D - Jaring-Jaring Kerucut",
            xaxis=dict(range=[-4, 4], showgrid=True, zeroline=False, scaleanchor="y", scaleratio=1),
            yaxis=dict(range=[-3, 5], showgrid=True, zeroline=False),
            width=500, height=500,
            shapes=shapes_kerucut
        )
        st.plotly_chart(fig_net, use_container_width=True)

# --- FOOTER SIDEBAR ---
st.sidebar.markdown("---")
st.sidebar.caption("Pengembang: Mochammad Rifqi Al Khadziq")
