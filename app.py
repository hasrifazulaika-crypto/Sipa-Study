import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import numpy as np
import json
import os
import datetime
import random
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# KONFIGURASI HALAMAN & TEMA (UI/UX PREMIUM)
# ==========================================
st.set_page_config(
    page_title="SIPA STUDY — Kimia Kelas X Kurikulum Merdeka",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    .main-header {
        background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #312e81 100%);
        padding: 2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.25);
        border: 1px solid rgba(56, 189, 248, 0.25);
    }
    .main-header h1 {
        color: #ffffff;
        font-weight: 800;
        margin-bottom: 0.25rem;
        letter-spacing: -0.5px;
    }
    .main-header p {
        color: #bae6fd;
        font-size: 1.05rem;
        margin: 0;
    }
    .metric-card {
        background: #ffffff;
        border-radius: 14px;
        padding: 1.25rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        text-align: center;
    }
    .metric-val {
        font-size: 1.9rem;
        font-weight: 800;
        color: #1e3a8a;
    }
    .metric-label {
        font-size: 0.85rem;
        color: #64748b;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .chapter-card {
        background: #ffffff;
        border-left: 5px solid #0284c7;
        border-radius: 12px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.06);
        border-top: 1px solid #f1f5f9;
        border-right: 1px solid #f1f5f9;
        border-bottom: 1px solid #f1f5f9;
    }
    .badge-kurmer {
        background-color: #dbeafe;
        color: #1e40af;
        padding: 0.2rem 0.65rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 700;
        display: inline-block;
        margin-right: 0.4rem;
    }
    .badge-pengayaan {
        background-color: #f3e8ff;
        color: #6b21a8;
        padding: 0.2rem 0.65rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 700;
        display: inline-block;
        margin-right: 0.4rem;
    }
    .badge-source {
        background-color: #e0f2fe;
        color: #0369a1;
        padding: 0.2rem 0.65rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
    }
    .element-box {
        background: linear-gradient(145deg, #0f172a, #1e293b);
        color: white;
        padding: 1.5rem;
        border-radius: 14px;
        border: 2px solid #38bdf8;
        text-align: center;
    }
    .stButton>button {
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(2, 132, 199, 0.25);
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ==========================================
# DATA & PERSISTENSI LOKAL (JSON DATABASE)
# ==========================================
DATA_FILE = "sipa_study_data.json"

DEFAULT_SOURCES = [
    {
        "id": "src_bse_2009",
        "title": "Memahami Kimia 1: SMA/MA Untuk Kelas X, Semester 1 dan 2",
        "author": "Irvan Permana",
        "publisher": "Pusat Perbukuan, Departemen Pendidikan Nasional (PT. Intan Pariwara)",
        "year": 2009,
        "isbn": "978-979-068-177-4",
        "type": "Buku Teks Utama (BSE)"
    },
    {
        "id": "src_kurmer_cp",
        "title": "Capaian Pembelajaran Kimia Fase E (Kurikulum Merdeka)",
        "author": "Kemendikbudristek RI",
        "publisher": "Kemendikbudristek",
        "year": 2024,
        "isbn": "-",
        "type": "Acuan Kurikulum"
    }
]

DEFAULT_CHAPTERS = [
    {
        "id": "bab1",
        "judul": "Bab 1: Struktur Atom",
        "kategori": "Fase E (Inti & Pendalaman)",
        "sumber_id": "src_bse_2009",
        "halaman_buku": "1 - 20",
        "cp_tujuan": "Menentukan partikel dasar (proton, elektron, neutron), nomor atom & massa, isotop/isobar/isoton, Ar & Mr, konfigurasi elektron Bohr, dan perkembangan model atom.",
        "pengantar": "Atom merupakan partikel paling kecil yang masih mempunyai sifat unsur. Jari-jari suatu atom sekitar 3 - 15 nm (1 nm = 10^-9 m). Karena tidak dapat diamati langsung dengan mata telanjang, ilmuwan membangun model atom berdasarkan eksperimen.",
        "teori_lengkap": """### A. Partikel Penyusun Atom
1. **Elektron (e⁻)**: Bermuatan negatif (-1, atau -1,6 × 10⁻¹⁹ C), massa 9,11 × 10⁻²⁸ g (0,00055 sma). Ditemukan oleh **J.J. Thomson (1897)** melalui percobaan tabung sinar katode, dan muatannya ditentukan oleh **Robert Millikan (1909)**.
2. **Proton (p⁺)**: Bermuatan positif (+1, atau +1,6 × 10⁻¹⁹ C), massa 1,6726 × 10⁻²⁴ g (1,00728 sma). Ditemukan oleh **Eugen Goldstein (1886)** melalui percobaan sinar anode (sinar positif).
3. **Neutron (n⁰)**: Tidak bermuatan (0), massa 1,6750 × 10⁻²⁴ g (1,00866 sma). Ditemukan oleh **James Chadwick (1932)** menindaklanjuti percobaan Bothe & Becker (1930) pada berilium.

### B. Nomor Atom dan Nomor Massa
Notasi inti atom: **ᵃᴢX**
- **Z (Nomor Atom)** = jumlah proton (p) = jumlah elektron (pada atom netral).
- **A (Nomor Massa)** = jumlah proton (p) + jumlah neutron (n).
- Untuk **Ion Positif (kation)**: e = p - muatan.
- Untuk **Ion Negatif (anion)**: e = p + muatan.

### C. Isotop, Isobar, dan Isoton
- **Isotop**: Nomor atom (Z) sama, nomor massa (A) berbeda (contoh: ¹²₆C dan ¹⁴₆C).
- **Isobar**: Nomor massa (A) sama, nomor atom (Z) berbeda (contoh: ¹⁴₆C dan ¹⁴₇N).
- **Isoton**: Jumlah neutron (A - Z) sama dari unsur berbeda (contoh: ¹³₆C dan ¹⁴₇N, sama-sama n = 7).

### D. Massa Atom Relatif (Ar) dan Massa Molekul Relatif (Mr)
Sejak tahun 1961, standar pembanding yang digunakan adalah **1/12 massa 1 atom C-12** (= 1 sma = 1,66057 × 10⁻²⁴ g).
- **Mr = Σ Ar** (jumlah seluruh massa atom relatif penyusun molekul/rumus).

### E. Konfigurasi Elektron (Kulit Atom Bohr)
- Jumlah maksimum elektron pada kulit ke-n: **2n²** (K=2, L=8, M=18, N=32).
- Maksimum elektron pada kulit terluar adalah **8**.
- **Elektron valensi**: jumlah elektron pada kulit terluar (Contoh: ₁₁Na = 2, 8, 1 → e⁻ valensi = 1).

### F. Perkembangan Model Atom
1. **Dalton (1803)**: Bola pejal tidak dapat dibagi lagi. *Kelemahan*: tidak menjelaskan sifat listrik dan gaya gabung unsur.
2. **Thomson (1897)**: Model "roti kismis" — bola pejal bermuatan positif dengan elektron tersebar di dalamnya. *Kelemahan*: belum menjelaskan adanya inti atom.
3. **Rutherford (1910)**: Percobaan hamburan sinar alfa pada lempeng emas. Sebagian besar ruang atom adalah hampa; inti bermuatan positif sangat kecil dan padat. *Kelemahan*: tidak menjelaskan mengapa elektron tidak jatuh ke inti (bertentangan dengan teori Maxwell).
4. **Bohr (1913)**: Elektron beredar pada lintasan/kulit stasioner dengan tingkat energi tertentu tanpa memancarkan energi. Dapat berpindah lintasan dengan menyerap/melepas energi.
5. **Mekanika Kuantum**: Berdasarkan dualisme gelombang-partikel (Louis de Broglie, 1923), persamaan gelombang/orbital (Erwin Schrödinger, 1926), dan asas ketidakpastian (Werner Heisenberg, 1927).""",
        "contoh_harian": """- **Listrik Statis**: Menggosok penggaris plastik pada rambut kering membuatnya bermuatan sehingga dapat menarik potongan kertas kecil (membuktikan atom memiliki sifat listrik).
- **Kembang Api & Lampu Neon**: Perpindahan elektron antar tingkat energi (teori Bohr) memancarkan warna cahaya khas.""",
        "contoh_soal": {
            "soal": "Atom Magnesium disimbolkan dengan ²⁴₁₂Mg²⁺. Tentukan jumlah proton, neutron, dan elektronnya!",
            "diketahui": "Z = 12, A = 24, Muatan ion = +2",
            "ditanyakan": "Jumlah p, n, dan e?",
            "rumus": "p = Z | n = A - Z | e = p - muatan",
            "langkah": """1. Proton (p) = Z = 12.
2. Neutron (n) = A - Z = 24 - 12 = 12.
3. Karena ion positif (+2) berarti atom melepas 2 elektron, maka e = 12 - 2 = 10.""",
            "jawaban": "12 proton, 12 neutron, dan 10 elektron."
        },
        "rangkuman": "Atom terdiri dari inti (proton & neutron) dan elektron yang beredar pada kulit/orbital. Nomor atom menunjukkan identitas unsur (jumlah proton). Perkembangan model atom bergerak dari Dalton → Thomson → Rutherford → Bohr → Mekanika Kuantum berdasarkan fakta eksperimen."
    },
    {
        "id": "bab2",
        "judul": "Bab 2: Sistem Periodik Unsur",
        "kategori": "Fase E (Inti & Pendalaman)",
        "sumber_id": "src_bse_2009",
        "halaman_buku": "21 - 40",
        "cp_tujuan": "Membandingkan perkembangan tabel periodik, menentukan letak unsur dari konfigurasi elektron, mengklasifikasikan logam/nonlogam/metaloid, serta menganalisis sifat periodik unsur.",
        "pengantar": "Pengelompokan unsur berdasarkan kemiripan sifat sangat penting agar lebih dari seratus unsur di alam mudah dipelajari dan diprediksi sifat kimianya.",
        "teori_lengkap": """### A. Perkembangan Sistem Periodik
1. **Triade Dobereiner (1829)**: Kelompok berisi 3 unsur; massa atom unsur kedua merupakan rata-rata unsur pertama dan ketiga (Contoh: Li, Na, K).
2. **Hukum Oktaf Newlands (1864)**: Disusun berdasarkan kenaikan massa atom; unsur ke-1 mirip dengan ke-8. Hanya berlaku untuk unsur bermassa rendah (gas mulia belum ditemukan).
3. **Sistem Periodik Mendeleev (1869/1871)**: Disusun berdasarkan kenaikan massa atom & kemiripan sifat. *Kelebihan*: menyediakan kotak kosong & berhasil meramal unsur baru seperti Eka-Silikon (Germanium). *Kekurangan*: ada unsur terbalik seperti Te (128) sebelum I (127).
4. **Sistem Periodik Modern — Henry Moseley (1914)**: Disusun berdasarkan **kenaikan nomor atom** dan kemiripan sifat. Terdiri dari **7 Periode** (mendatar) dan **Golongan A (utama) & B (transisi)** (tegak).

### B. Hubungan Konfigurasi Elektron dengan Letak Unsur (Golongan A)
- **Nomor Periode** = Jumlah kulit atom.
- **Nomor Golongan** = Jumlah elektron valensi (kecuali Helium/He di VIIIA dengan e⁻ valensi 2).
- Nama Golongan A: IA (Alkali), IIA (Alkali Tanah), IIIA (Boron), IVA (Karbon), VA (Nitrogen), VIA (Oksigen), VIIA (Halogen), VIIIA (Gas Mulia).

### C. Logam, Nonlogam, dan Metaloid
- **Logam**: Mengkilap, penghantar panas & listrik baik, dapat ditempa (**maleabilitas**), dapat ditarik menjadi kawat (**duktilitas**).
- **Metaloid (semilogam)**: Terletak di batas tangga diagonal (contoh: B, Si, Ge, As, Sb, Te).

### D. Sifat-Sifat Periodik Unsur
| Sifat Periodik | Dalam 1 Golongan (Atas → Bawah) | Dalam 1 Periode (Kiri → Kanan) |
| :--- | :--- | :--- |
| **Jari-jari Atom** | Makin Besar | Makin Kecil |
| **Energi Ionisasi** | Makin Kecil | Makin Besar |
| **Afinitas Elektron** | Makin Kecil | Makin Besar |
| **Keelektronegatifan** | Makin Kecil | Makin Besar |""",
        "contoh_harian": """- **Kabel Listrik & Alat Masak**: Memanfaatkan sifat duktilitas, maleabilitas, serta daya hantar listrik dan panas dari logam (seperti Cu dan Al).
- **Chip Komputer**: Memanfaatkan sifat semikonduktor dari unsur metaloid Silikon (Si).""",
        "contoh_soal": {
            "soal": "Suatu unsur X memiliki nomor atom 17 (₁₇Cl). Tentukan letak unsur tersebut dalam sistem periodik modern!",
            "diketahui": "Nomor atom (Z) = 17",
            "ditanyakan": "Periode dan golongan unsur X?",
            "rumus": "Periode = jumlah kulit | Golongan A = elektron valensi",
            "langkah": """1. Buat konfigurasi elektron: 2, 8, 7.
2. Jumlah kulit = 3 (K, L, M) → Periode 3.
3. Elektron valensi = 7 → Golongan VIIA (Halogen).""",
            "jawaban": "Periode 3, Golongan VIIA."
        },
        "rangkuman": "Sistem periodik modern (Moseley) disusun berdasarkan kenaikan nomor atom. Jumlah kulit menentukan periode, elektron valensi menentukan golongan utama. Jari-jari atom berbanding terbalik dengan energi ionisasi, afinitas elektron, dan keelektronegatifan."
    },
    {
        "id": "bab3",
        "judul": "Bab 3: Ikatan Kimia",
        "kategori": "Fase E (Pendalaman)",
        "sumber_id": "src_bse_2009",
        "halaman_buku": "41 - 54",
        "cp_tujuan": "Menjelaskan kaidah duplet & oktet, pembentukan ikatan ion, kovalen (tunggal/rangkap/koordinasi), ikatan logam, serta sifat fisis senyawanya.",
        "pengantar": "Atom-atom jarang berada bebas di alam; mereka berikatan dengan atom lain untuk mencapai konfigurasi elektron yang stabil seperti gas mulia (duplet/oktet).",
        "teori_lengkap": """### A. Susunan Elektron Stabil (Kaidah Duplet & Oktet)
- Gas mulia (VIIIA) sangat stabil karena kulit terluarnya terisi penuh (2 untuk He = **duplet**, 8 untuk Ne, Ar, Kr, Xe, Rn = **oktet**).
- Atom dengan e⁻ valensi 1, 2, 3 cenderung **melepas elektron** (membentuk ion positif).
- Atom dengan e⁻ valensi 4, 5, 6, 7 cenderung **menerima elektron** atau **memakai bersama**.

### B. Jenis-Jenis Ikatan Kimia
1. **Ikatan Ion (Elektrovalen)**: Serah terima elektron antara **logam** dan **nonlogam** akibat gaya tarik elektrostatik (Contoh: NaCl, MgBr₂, K₂O).
2. **Ikatan Kovalen**: Pemakaian bersama pasangan elektron antara sesama **nonlogam**.
   - Tunggal (H–H), Rangkap dua (O=O), Rangkap tiga (N≡N).
   - **Polar**: Ada perbedaan keelektronegatifan & tidak simetris (contoh: HCl, H₂O, NH₃).
   - **Nonpolar**: Tidak ada kutub muatan (contoh: Br₂, CH₄, CO₂).
3. **Ikatan Kovalen Koordinasi**: Pasangan elektron milik bersama berasal dari **satu atom saja** (Contoh: ion NH₄⁺).
4. **Ikatan Logam**: Gaya tarik antara ion positif logam dengan lautan elektron valensi yang bergerak bebas.

### C. Perbandingan Sifat Fisis
- **Senyawa Ion**: Titik didih/leleh tinggi, keras tapi rapuh, larut dalam air, menghantarkan listrik dalam bentuk **lelehan dan larutan** (padatan tidak).
- **Senyawa Kovalen**: Titik didih/leleh rendah, lunak, umumnya larut di pelarut organik, umumnya tidak menghantarkan listrik.""",
        "contoh_harian": """- **Garam Dapur (NaCl)**: Contoh senyawa ionik yang berwujud kristal padat pada suhu ruang dan larut dalam air.
- **Air (H₂O)**: Ikatan kovalen polar yang memiliki tegangan permukaan tinggi sehingga serangga kecil dapat berjalan di atas permukaan air.""",
        "contoh_soal": {
            "soal": "Unsur A berasal dari golongan IIA dan B dari golongan VIA. Tentukan rumus senyawa ion yang terbentuk!",
            "diketahui": "A (Gol IIA → melepas 2 e⁻ → A²⁺), B (Gol VIA → menangkap 2 e⁻ → B²⁻)",
            "ditanyakan": "Rumus senyawa ionik?",
            "rumus": "Jumlah muatan positif = jumlah muatan negatif",
            "langkah": "A²⁺ + B²⁻ → AB (karena +2 dan -2 sudah netral dengan perbandingan 1:1).",
            "jawaban": "AB"
        },
        "rangkuman": "Atom berikatan agar stabil sesuai kaidah duplet/oktet. Ikatan ion terjadi melalui serah terima elektron, ikatan kovalen melalui pemakaian bersama, dan ikatan logam melalui awan elektron bebas."
    },
    {
        "id": "bab4",
        "judul": "Bab 4: Stoikiometri & Hukum Dasar Kimia",
        "kategori": "Fase E (Inti & Pendalaman)",
        "sumber_id": "src_bse_2009",
        "halaman_buku": "55 - 84",
        "cp_tujuan": "Menuliskan tata nama senyawa, menyetarakan persamaan reaksi, membuktikan 5 hukum dasar kimia, serta melakukan perhitungan mol, rumus empiris/molekul, air kristal, dan pereaksi pembatas.",
        "pengantar": "Stoikiometri adalah ilmu hitung kimia. Sama seperti kita menimbang beras dalam kilogram ketimbang menghitung butirannya, kimiawan menggunakan satuan 'mol' untuk menghitung partikel atom dan molekul.",
        "teori_lengkap": """### A. Tata Nama Senyawa (IUPAC)
- **Biner Logam + Nonlogam (Ion)**: Nama logam + nonlogam berakhiran *-ida*. Jika muatan logam > 1 jenis, beri angka Romawi (Contoh: Cu₂O = tembaga(I) oksida).
- **Biner Nonlogam + Nonlogam (Kovalen)**: Gunakan awalan Yunani (mono, di, tri, tetra, penta, heksa, ...). Contoh: CO₂ = karbon dioksida, P₄O₁₀ = tetrafosforus dekaoksida.
- **Asam, Basa, Garam**: HCl = asam klorida, NaOH = natrium hidroksida, Al₂(SO₄)₃ = aluminium sulfat.

### B. Hukum Dasar Kimia
1. **Lavoisier (Kekekalan Massa)**: Massa zat sebelum dan sesudah reaksi adalah sama.
2. **Proust (Perbandingan Tetap)**: Perbandingan massa unsur dalam senyawa selalu tetap (Contoh H₂O: H : O = 1 : 8).
3. **Dalton (Kelipatan Perbandingan)**: Jika 2 unsur membentuk >1 senyawa dan massa salah satu unsur dibuat sama, perbandingan unsur lainnya adalah bilangan bulat sederhana.
4. **Gay-Lussac (Perbandingan Volume)**: Pada T & P sama, volume gas-gas bereaksi berbanding sebagai bilangan bulat sederhana.
5. **Avogadro**: Pada T & P sama, gas bervolume sama mengandung jumlah molekul yang sama.

### C. Konsep Mol & Rumus Kunci
- **1 mol** = **6,02 × 10²³** partikel (Bilangan Avogadro, L).
- **n = m / Mr** (massa dalam gram).
- **V (STP, 0°C, 1 atm) = n × 22,4 L**.
- **Gas Ideal (non-STP)**: **P × V = n × R × T** (R = 0,082 L·atm/mol·K).
- **Pereaksi Pembatas**: Pereaksi yang habis lebih dahulu (hasil bagi mol / koefisien paling kecil).""",
        "contoh_harian": """- **Memasak & Resep**: Menentukan pereaksi pembatas mirip dengan membuat kue — jika tepung habis duluan meski gula masih banyak, jumlah kue dibatasi oleh tepung.
- **Pembakaran Kayu**: Terlihat lebih ringan karena gas CO₂ dan uap air terlepas ke udara bebas; jika ditimbang dalam wadah tertutup, massanya tetap (Lavoisier).""",
        "contoh_soal": {
            "soal": "Hitung volume 0,5 mol gas hidrogen (H₂) yang dihasilkan pada keadaan STP (0°C, 1 atm)!",
            "diketahui": "n = 0,5 mol, keadaan STP (V_m = 22,4 L/mol)",
            "ditanyakan": "Volume gas (V)?",
            "rumus": "V = n × 22,4 L",
            "langkah": "V = 0,5 mol × 22,4 L/mol = 11,2 L.",
            "jawaban": "11,2 liter."
        },
        "rangkuman": "Persamaan reaksi setara mematuhi Hukum Lavoisier. Konsep mol menjadi jembatan penghitung antara massa (g), jumlah partikel (L = 6,02×10²³), dan volume gas (22,4 L di STP)."
    },
    {
        "id": "bab5",
        "judul": "Bab 5: Larutan Elektrolit & Non-Elektrolit",
        "kategori": "Fase E (Pendalaman)",
        "sumber_id": "src_bse_2009",
        "halaman_buku": "93 - 103",
        "cp_tujuan": "Membedakan sifat hantaran listrik larutan elektrolit kuat, lemah, dan non-elektrolit serta mengaitkannya dengan jenis ikatan kimia.",
        "pengantar": "Larutan adalah campuran homogen antara zat terlarut dan pelarut. Salah satu sifat paling penting dari larutan di laboratorium maupun tubuh manusia adalah kemampuannya menghantarkan listrik.",
        "teori_lengkap": """### A. Mengapa Larutan Elektrolit Menghantarkan Listrik?
Menurut **Svante Arrhenius**, elektrolit di dalam air terurai menjadi **ion-ion yang bergerak bebas**. Ion-ion inilah yang membawa muatan listrik.
- **Elektrolit Kuat (α = 1)**: Terionisasi sempurna (lampu terang, banyak gelembung). Contoh: asam kuat (HCl, H₂SO₄, HNO₃), basa kuat (NaOH, KOH, Ba(OH)₂), dan garam mudah larut (NaCl).
- **Elektrolit Lemah (0 < α < 1)**: Terionisasi sebagian (lampu redup/mati, sedikit gelembung). Contoh: asam lemah (CH₃COOH, HCN, H₂CO₃), basa lemah (NH₄OH).
- **Non-Elektrolit (α = 0)**: Tidak terionisasi (lampu mati, tidak ada gelembung). Contoh: gula (C₁₂H₂₂O₁₁), urea, alkohol/etanol.

### B. Daya Hantar Berdasarkan Wujud
| Jenis Senyawa | Padatan | Lelehan | Larutan (dalam Air) |
| :--- | :--- | :--- | :--- |
| **Senyawa Ion (NaCl)** | Tidak | **Ya** | **Ya** |
| **Senyawa Kovalen Polar (HCl)** | Tidak | Tidak | **Ya** |
| **Non-Elektrolit (Gula)** | Tidak | Tidak | Tidak |""",
        "contoh_harian": """- **Cairan Tubuh & Oralit**: Tubuh manusia membutuhkan ion Na⁺ dan K⁺ (elektrolit) agar impuls saraf bekerja normal.
- **Air Aki**: Menggunakan larutan asam sulfat (H₂SO₄), contoh elektrolit kuat.""",
        "contoh_soal": {
            "soal": "Mengapa lelehan NaCl dapat menghantarkan listrik, sedangkan padatan NaCl tidak?",
            "diketahui": "NaCl adalah senyawa ion.",
            "ditanyakan": "Perbedaan daya hantar wujud padat vs lelehan?",
            "rumus": "Syarat konduksi listrik: adanya ion bebas bergerak.",
            "langkah": "Dalam padatan, ion Na⁺ dan Cl⁻ terikat kuat dalam kisi kristal sehingga tidak bebas bergerak. Saat dilelehkan, ikatannya melonggar sehingga ion-ion dapat bergerak bebas.",
            "jawaban": "Lelehan NaCl memiliki ion-ion yang bergerak bebas, sedangkan pada padatan ionnya diam/terikat."
        },
        "rangkuman": "Larutan elektrolit mengandung ion bebas bergerak sehingga menghantarkan listrik. Kekuatan elektrolit dinyatakan dengan derajat disosiasi (α)."
    },
    {
        "id": "bab6",
        "judul": "Bab 6: Reaksi Reduksi Oksidasi (Redoks)",
        "kategori": "Fase E (Pendalaman)",
        "sumber_id": "src_bse_2009",
        "halaman_buku": "105 - 115",
        "cp_tujuan": "Membedakan konsep redoks berdasarkan oksigen, elektron, dan biloks; menentukan biloks unsur, oksidator, reduktor, serta tata nama Alfred Stock.",
        "pengantar": "Perkaratan besi dan perubahan warna daging apel yang dikupas menjadi kecokelatan adalah contoh nyata reaksi oksidasi yang kita temui setiap hari.",
        "teori_lengkap": """### A. Tiga Konsep Perkembangan Redoks
1. **Berdasarkan Oksigen**: Oksidasi = mengikat O₂ | Reduksi = melepas O₂.
2. **Berdasarkan Elektron**: Oksidasi = melepas e⁻ | Reduksi = menerima e⁻.
3. **Berdasarkan Bilangan Oksidasi (Biloks)**: Oksidasi = **naik** biloks | Reduksi = **turun** biloks.

### B. Istilah Penting
- **Oksidator**: Zat yang mengalami **reduksi** (menyebabkan zat lain teroksidasi).
- **Reduktor**: Zat yang mengalami **oksidasi** (menyebabkan zat lain tereduksi).
- **Autoredoks (Disproporsionasi)**: Satu unsur mengalami oksidasi dan reduksi sekaligus.

### C. Aturan Penentuan Biloks Utama
- Unsur bebas (Na, Fe, O₂, H₂, S₈) = **0**.
- Ion monoatom = muatan ionnya (misal Na⁺ = +1, S²⁻ = -2).
- Golongan IA = +1, IIA = +2, F = -1.
- Hidrogen (H) = **+1** (kecuali hidrida logam seperti NaH = -1).
- Oksigen (O) = **-2** (kecuali peroksida H₂O₂ = -1, OF₂ = +2).
- Total biloks senyawa netral = **0**; ion poliatom = muatan ion.

### D. Tata Nama Sistem Stock (Alfred Stock)
Biloks unsur yang memiliki lebih dari 1 biloks ditulis dengan **angka Romawi** tanpa spasi. Contoh: FeO = besi(II) oksida, PCl₅ = fosfor(V) klorida.""",
        "contoh_harian": """- **Apel Kecokelatan**: Oksidasi enzimatis saat daging buah terpapar oksigen udara.
- **Perkaratan Besi (Fe₂O₃)**: Reaksi oksidasi logam besi oleh oksigen dan air.""",
        "contoh_soal": {
            "soal": "Tentukan bilangan oksidasi atom Cl dalam senyawa HClO₄!",
            "diketahui": "HClO₄ netral, biloks H = +1, biloks O = -2",
            "ditanyakan": "Biloks Cl?",
            "rumus": "Σ biloks = 0 → biloks H + biloks Cl + 4(biloks O) = 0",
            "langkah": "(+1) + Cl + 4(-2) = 0 → 1 + Cl - 8 = 0 → Cl - 7 = 0 → Cl = +7.",
            "jawaban": "+7"
        },
        "rangkuman": "Oksidasi adalah kenaikan biloks/pelepasan elektron; reduksi adalah penurunan biloks/penerimaan elektron. Keduanya selalu terjadi bersamaan dalam reaksi redoks."
    },
    {
        "id": "bab7",
        "judul": "Bab 7: Hidrokarbon & Minyak Bumi",
        "kategori": "Fase E (Pengayaan & Kontekstual)",
        "sumber_id": "src_bse_2009",
        "halaman_buku": "117 - 152",
        "cp_tujuan": "Mendeskripsikan kekhasan atom karbon, posisi atom C (1°–4°), tata nama & isomer alkana/alkena/alkuna, fraksi minyak bumi, bilangan oktan, dan dampak pembakaran bahan bakar.",
        "pengantar": "Sejak Friedrich Wöhler mensintesis urea dari amonium sianat pada 1828, kimia karbon berkembang pesat. Dari plastik hingga bahan bakar kendaraan, semuanya berasal dari senyawa hidrokarbon.",
        "teori_lengkap": """### A. Kekhasan Atom Karbon (₆C)
- Memiliki 4 elektron valensi sehingga mampu membentuk **4 ikatan kovalen kuat** dan membentuk rantai karbon (terbuka/alifatik & tertutup/siklik).
- **Posisi Atom C**: Primer (1°, mengikat 1 C), Sekunder (2°, mengikat 2 C), Tersier (3°, mengikat 3 C), Kuartener (4°, mengikat 4 C).

### B. Alkana, Alkena, dan Alkuna
| Golongan | Ikatan | Rumus Umum | Sifat |
| :--- | :--- | :--- | :--- |
| **Alkana** | Tunggal (C–C) | **CₙH₂ₙ₊₂** | Jenuh (parafin) |
| **Alkena** | Rangkap 2 (C=C) | **CₙH₂ₙ** | Tak jenuh |
| **Alkuna** | Rangkap 3 (C≡C) | **CₙH₂ₙ₋₂** | Tak jenuh |

### C. Minyak Bumi & Bilangan Oktan
- Dipisahkan melalui **distilasi bertingkat** berdasarkan perbedaan titik didih: Gas (C₁–C₄) → Bensin (C₅–C₁₀) → Nafta → Kerosin (C₁₁–C₁₄) → Solar (C₁₅–C₁₇) → Pelumas → Lilin → Bitumen/Aspal.
- **Bilangan Oktan**: Mengukur kemampuan bensin mengatasi ketukan (*knocking*). n-heptana = **0**, isooktana = **100**.
- **Dampak Pembakaran**: TEL (mengandung timbal/Pb beracun), pembakaran tidak sempurna menghasilkan gas **CO** (mengikat hemoglobin 200× lebih kuat dari O₂), dan gas **SO₂** penyebab hujan asam.""",
        "contoh_harian": """- **Gas LPG & Karbit**: Propana/butana (alkana) digunakan untuk memasak, sedangkan etuna/asetilena (alkuna) dipakai untuk mengelas logam dan mematangkan buah.
- **Bensin & Lingkungan**: Penggunaan bensin bebas timbal (tanpa TEL) mencegah pencemaran logam berat Pb.""",
        "contoh_soal": {
            "soal": "Jika suatu bensin memiliki komposisi 65% isooktana dan 35% n-heptana, berapakah bilangan oktannya?",
            "diketahui": "Isooktana = 65% (nilai 100), n-heptana = 35% (nilai 0)",
            "ditanyakan": "Bilangan oktan?",
            "rumus": "Bilangan oktan = % isooktana",
            "langkah": "Karena n-heptana bernilai 0 dan isooktana bernilai 100, maka bilangan oktan = (65% × 100) + (35% × 0) = 65.",
            "jawaban": "65"
        },
        "rangkuman": "Hidrokarbon hanya tersusun atas C dan H. Minyak bumi dipisahkan dengan distilasi bertingkat; pembakaran tidak sempurna menghasilkan CO yang beracun dan CO₂ pemicu efek rumah kaca."
    },
    {
        "id": "bab_green",
        "judul": "Modul Khusus: Kimia Hijau & Keselamatan Lab",
        "kategori": "Fase E (Inti Kurikulum Merdeka)",
        "sumber_id": "src_kurmer_cp",
        "halaman_buku": "Suplemen CP",
        "cp_tujuan": "Memahami prinsip Kimia Hijau (Green Chemistry), keselamatan kerja laboratorium, dan metode ilmiah dalam mendukung pembangunan berkelanjutan.",
        "pengantar": "Sebagai materi utama dalam Kurikulum Merdeka Fase E (pelengkap buku BSE 2009), Kimia Hijau mengajak kita merancang produk dan proses kimia yang ramah lingkungan dan aman bagi kesehatan.",
        "teori_lengkap": """### A. Keselamatan Kerja Laboratorium
- Gunakan alat pelindung diri (APD): jas lab, kacamata pelindung (*goggles*), sarung tangan, dan sepatu tertutup.
- Kenali simbol bahaya bahan kimia: *Flammable* (mudah terbakar), *Corrosive* (korosif), *Toxic* (beracun), *Oxidizing* (pengoksidasi).
- Saat mengencerkan asam pekat: **tuangkan asam ke dalam air**, bukan air ke dalam asam!

### B. Prinsip Utama Kimia Hijau (Green Chemistry)
1. **Mencegah limbah** lebih baik daripada mengolah limbah.
2. **Ekonomi atom**: memaksimalkan bahan awal menjadi produk.
3. **Sintesis bahan kimia yang tidak berbahaya** dan penggunaan pelarut aman.
4. **Efisiensi energi** (reaksi pada suhu/tekanan ruang bila memungkinkan).
5. **Penggunaan bahan baku terbarukan** (misal bioetanol).
6. **Produk mudah terurai (*biodegradable*)** di lingkungan.""",
        "contoh_harian": """- **Penggantian TEL dengan MTBE/Etanol**: Mengurangi emisi logam berat timbal.
- **Kantong Plastik Biodegradable**: Terbuat dari pati singkong agar mudah terurai mikroorganisme.""",
        "contoh_soal": {
            "soal": "Mengapa penggunaan katalis mendukung prinsip Kimia Hijau?",
            "diketahui": "Katalis mempercepat reaksi dan menurunkan energi aktivasi.",
            "ditanyakan": "Kaitan katalis dengan Kimia Hijau?",
            "rumus": "Prinsip efisiensi energi & pengurangan limbah.",
            "langkah": "Katalis memungkinkan reaksi berlangsung lebih cepat pada suhu lebih rendah (hemat energi) dan dapat digunakan berulang kali sehingga mengurangi limbah.",
            "jawaban": "Menghemat energi dan meminimalkan limbah reaksi."
        },
        "rangkuman": "Kimia Hijau berfokus pada pencegahan polusi dari sumbernya, sejalan dengan penggunaan laboratorium yang aman dan bertanggung jawab."
    }
]

DEFAULT_QUESTIONS = [
    # BAB 1
    {"bab": "bab1", "level": "Level 1", "tanya": "Inti atom terdiri atas ....", "opsi": ["proton", "neutron", "elektron", "proton dan neutron", "neutron dan elektron"], "jawab": "proton dan neutron", "bahas": "Inti atom (nukleon) tersusun atas proton yang bermuatan positif dan neutron yang tidak bermuatan (netral)."},
    {"bab": "bab1", "level": "Level 1", "tanya": "Model atom 'roti kismis' dikemukakan oleh ....", "opsi": ["Dalton", "Thomson", "Rutherford", "Bohr", "Chadwick"], "jawab": "Thomson", "bahas": "J.J. Thomson (1897) mengusulkan model bola pejal bermuatan positif yang di dalamnya tersebar elektron seperti kismis pada roti."},
    {"bab": "bab1", "level": "Level 2", "tanya": "Atom yang mempunyai jumlah neutron di dalam inti sama disebut ....", "opsi": ["Isotop", "Isobar", "Isoton", "Isodiaphere", "Isomer"], "jawab": "Isoton", "bahas": "Isoton adalah atom dari unsur berbeda yang memiliki jumlah neutron (A - Z) sama."},
    {"bab": "bab1", "level": "Level 2", "tanya": "Muatan satu partikel elektron sebesar 1,6 × 10⁻¹⁹ coulomb ditemukan oleh ....", "opsi": ["Thomson", "Goldstein", "Millikan", "Chadwick", "Rutherford"], "jawab": "Millikan", "bahas": "Robert Millikan (1909) berhasil menentukan muatan 1 elektron melalui percobaan tetes minyak."},
    {"bab": "bab1", "level": "Level 3", "tanya": "Salah satu isotop rubidium mempunyai nomor atom 37 dan nomor massa 85. Atom tersebut mengandung ....", "opsi": ["48 p, 37 n, 48 e", "37 p, 37 n, 48 e", "37 p, 48 n, 37 e", "37 p, 85 n, 37 e", "48 p, 37 e, 37 n"], "jawab": "37 p, 48 n, 37 e", "bahas": "p = Z = 37; n = A - Z = 85 - 37 = 48; karena netral maka e = p = 37."},
    {"bab": "bab1", "level": "Level 3", "tanya": "Susunan elektron pada kulit K, L, M, N untuk kalsium (Z = 20) adalah ....", "opsi": ["2, 8, 10, 0", "2, 8, 9, 1", "2, 8, 8, 2", "2, 0, 6, 2", "2, 8, 20"], "jawab": "2, 8, 8, 2", "bahas": "Maksimum elektron kulit terluar adalah 8, sehingga 20 elektron disusun: K=2, L=8, M=8, N=2."},
    {"bab": "bab1", "level": "Level 4", "tanya": "Diketahui nomor atom S = 16. Jumlah elektron pada ion S²⁻ adalah ....", "opsi": ["14", "15", "16", "17", "18"], "jawab": "18", "bahas": "Ion bermuatan -2 berarti menerima 2 elektron tambahan: e = 16 + 2 = 18."},
    {"bab": "bab1", "level": "Level 5", "tanya": "Kelemahan mendasar model atom Rutherford adalah ....", "opsi": ["atom identik", "belum tahu inti positif", "belum tahu proton positif", "tidak dapat menjelaskan alasan elektron tidak jatuh ke inti", "atom adalah bola pejal"], "jawab": "tidak dapat menjelaskan alasan elektron tidak jatuh ke inti", "bahas": "Menurut teori Maxwell, muatan bergerak melingkar akan memancarkan energi sehingga elektron seharusnya kehilangan energi dan jatuh ke inti."},
    # BAB 2
    {"bab": "bab2", "level": "Level 1", "tanya": "Unsur yang berselisih 1 oktaf menunjukkan persamaan sifat. Pernyataan ini ditemukan oleh ....", "opsi": ["J.W. Dobereiner", "A.R. Newlands", "D.I. Mendeleev", "Lothar Meyer", "Roentgen"], "jawab": "A.R. Newlands", "bahas": "Hukum Oktaf Newlands (1864) menyatakan unsur ke-1 mirip dengan unsur ke-8 berdasarkan kenaikan massa atom."},
    {"bab": "bab2", "level": "Level 2", "tanya": "Unsur yang TIDAK termasuk golongan gas mulia adalah ....", "opsi": ["He", "Ne", "Se", "Kr", "Rn"], "jawab": "Se", "bahas": "Se (Selenium) terletak pada golongan VIA (Oksigen), bukan VIIIA (Gas Mulia)."},
    {"bab": "bab2", "level": "Level 3", "tanya": "Unsur yang terletak pada golongan VIIA dan periode 3 mempunyai nomor atom ....", "opsi": ["17", "27", "37", "21", "32"], "jawab": "17", "bahas": "Periode 3 = 3 kulit, golongan VIIA = e⁻ valensi 7 → konfigurasi 2, 8, 7 → Z = 17 (Cl)."},
    {"bab": "bab2", "level": "Level 4", "tanya": "Pernyataan yang SALAH mengenai sifat periodik unsur dalam satu golongan dari atas ke bawah adalah ....", "opsi": ["jari-jari atom semakin kecil", "energi ionisasi semakin kecil", "afinitas elektron semakin kecil", "keelektronegatifan semakin kecil", "sifat logam bertambah besar"], "jawab": "jari-jari atom semakin kecil", "bahas": "Dalam satu golongan dari atas ke bawah jumlah kulit bertambah sehingga jari-jari atom semakin BESAR."},
    {"bab": "bab2", "level": "Level 5", "tanya": "Urutan kenaikan keelektronegatifan yang benar untuk unsur halogen adalah ....", "opsi": ["F, Cl, Br", "F, Br, Cl", "Br, Cl, F", "Br, F, Cl", "Cl, Br, F"], "jawab": "Br, Cl, F", "bahas": "Keelektronegatifan dari atas ke bawah menurun (F paling elektronegatif), jadi urutannya Br < Cl < F."},
    # BAB 3
    {"bab": "bab3", "level": "Level 1", "tanya": "Berikut ini yang merupakan konfigurasi elektron gas mulia yang stabil adalah ....", "opsi": ["2, 2", "2, 8, 8", "2, 8, 8, 2", "2, 8, 6", "2, 8, 8, 4"], "jawab": "2, 8, 8", "bahas": "Konfigurasi 2, 8, 8 (Argon, Z=18) memenuhi kaidah oktet dengan 8 elektron valensi."},
    {"bab": "bab3", "level": "Level 2", "tanya": "Atom Mg (Z = 12) mencapai kestabilan dengan membentuk ion bermuatan ....", "opsi": ["-2", "-1", "0", "+1", "+2"], "jawab": "+2", "bahas": "₁₂Mg: 2, 8, 2. Agar stabil (oktet), ia melepas 2 elektron membentuk ion Mg²⁺."},
    {"bab": "bab3", "level": "Level 3", "tanya": "Pada molekul N₂, jumlah pasangan elektron yang digunakan bersama adalah ....", "opsi": ["1", "2", "3", "4", "5"], "jawab": "3", "bahas": "Nitrogen memiliki 5 elektron valensi, butuh 3 elektron lagi untuk oktet sehingga membentuk ikatan rangkap tiga (N≡N)."},
    {"bab": "bab3", "level": "Level 4", "tanya": "Pasangan senyawa berikut yang keduanya merupakan senyawa ion adalah ....", "opsi": ["KCl dan HCl", "H₂O dan KI", "SO₂ dan HCl", "CH₄ dan NH₃", "NaCl dan KBr"], "jawab": "NaCl dan KBr", "bahas": "Na, K adalah logam (gol IA), sedangkan Cl, Br adalah nonlogam (gol VIIA) → ikatan ion."},
    {"bab": "bab3", "level": "Level 5", "tanya": "Ikatan kovalen koordinasi terdapat pada spesi ....", "opsi": ["H₂O", "NH₄⁺", "CH₄", "HF", "C₂H₄"], "jawab": "NH₄⁺", "bahas": "Dalam ion amonium (NH₄⁺), satu pasangan elektron bebas dari N dipakai bersama dengan ion H⁺."},
    # BAB 4
    {"bab": "bab4", "level": "Level 1", "tanya": "Hukum Kekekalan Massa ('Massa zat sebelum dan sesudah reaksi selalu tetap') dikemukakan oleh ....", "opsi": ["Proust", "Dalton", "Lavoisier", "Gay-Lussac", "Avogadro"], "jawab": "Lavoisier", "bahas": "Antoine Laurent Lavoisier merumuskan Hukum Kekekalan Massa melalui percobaan pemanasan merkuri tertutup."},
    {"bab": "bab4", "level": "Level 2", "tanya": "Nama yang benar untuk senyawa Cu₂S adalah ....", "opsi": ["tembaga(II) sulfida", "tembaga(I) sulfida", "dikuprum monosulfida", "tembaga(II) sulfat", "tembaga sulfat"], "jawab": "tembaga(I) sulfida", "bahas": "Muatan S = -2, maka 2 atom Cu harus bermuatan total +2 → tiap Cu = +1 → tembaga(I) sulfida."},
    {"bab": "bab4", "level": "Level 3", "tanya": "Perbandingan massa H : O dalam air adalah 1 : 8. Jika 15 g hidrogen habis bereaksi, massa air yang dihasilkan adalah ....", "opsi": ["115 g", "125 g", "135 g", "235 g", "335 g"], "jawab": "135 g", "bahas": "m(O) = 8 × 15 = 120 g. Sesuai Lavoisier, m(air) = 15 + 120 = 135 gram."},
    {"bab": "bab4", "level": "Level 4", "tanya": "Sebanyak 0,5 mol Mg bereaksi habis dengan HCl berlebih menghasilkan H₂. Volume gas H₂ pada STP adalah ....", "opsi": ["1,12 L", "2,24 L", "15,60 L", "11,20 L", "22,40 L"], "jawab": "11,20 L", "bahas": "Koefisien Mg : H₂ = 1 : 1 → n(H₂) = 0,5 mol → V = 0,5 × 22,4 = 11,2 L."},
    # BAB 5
    {"bab": "bab5", "level": "Level 1", "tanya": "Bahan-bahan berikut tergolong larutan non-elektrolit, KECUALI ....", "opsi": ["alkohol", "air gula", "spirtus", "larutan urea", "air garam"], "jawab": "air garam", "bahas": "Air garam (NaCl) terurai menjadi ion Na⁺ dan Cl⁻ sehingga bersifat elektrolit kuat."},
    {"bab": "bab5", "level": "Level 2", "tanya": "Zat yang dalam lelehannya TIDAK dapat menghantarkan listrik adalah ....", "opsi": ["NaCl", "C₁₂H₂₂O₁₁", "CaCl₂", "KI", "Al₂(SO₄)₃"], "jawab": "C₁₂H₂₂O₁₁", "bahas": "Sukrosa/gula (C₁₂H₂₂O₁₁) adalah senyawa kovalen non-elektrolit yang tidak menghasilkan ion bebas."},
    {"bab": "bab5", "level": "Level 3", "tanya": "Larutan elektrolit dapat menghantarkan listrik apabila mengandung ....", "opsi": ["elektron bebas", "air konduktor", "air terionisasi", "logam penghantar", "ion-ion yang bergerak bebas"], "jawab": "ion-ion yang bergerak bebas", "bahas": "Menurut teori Arrhenius, daya hantar listrik larutan berasal dari pergerakan ion positif dan negatif."},
    # BAB 6
    {"bab": "bab6", "level": "Level 1", "tanya": "Bilangan oksidasi klor dalam senyawa HClO₄ adalah ....", "opsi": ["-1", "+1", "+3", "+5", "+7"], "jawab": "+7", "bahas": "(+1) + Cl + 4(-2) = 0 → Cl = +7."},
    {"bab": "bab6", "level": "Level 2", "tanya": "Bilangan oksidasi hidrogen = -1 terdapat pada senyawa ....", "opsi": ["NH₃", "NaH", "PH₃", "HNO₃", "H₂O"], "jawab": "NaH", "bahas": "Dalam hidrida logam (logam IA/IIA), H memiliki biloks -1."},
    {"bab": "bab6", "level": "Level 3", "tanya": "Pada reaksi Mg(s) + 2HCl(aq) → MgCl₂(aq) + H₂(g), spesi yang bertindak sebagai oksidator adalah ....", "opsi": ["logam Mg", "asam klorida (HCl)", "MgCl₂", "Mg(I) klorida", "gas H₂"], "jawab": "asam klorida (HCl)", "bahas": "Biloks H turun dari +1 (di HCl) menjadi 0 (di H₂), sehingga HCl mengalami reduksi dan bertindak sebagai oksidator."},
    # BAB 7
    {"bab": "bab7", "level": "Level 1", "tanya": "Rumus umum golongan alkuna adalah ....", "opsi": ["CₙH₂ₙ", "CₙH₂ₙ₊₂", "CₙH₂ₙ₋₂", "CₙHₙ", "CₙHₙ₋₁"], "jawab": "CₙH₂ₙ₋₂", "bahas": "Alkuna memiliki minimal 1 ikatan rangkap tiga dengan rumus umum CₙH₂ₙ₋₂."},
    {"bab": "bab7", "level": "Level 2", "tanya": "Proses pemisahan minyak mentah menjadi fraksi bahan bakar dilakukan dengan cara ....", "opsi": ["sublimasi", "kromatografi", "ekstraksi", "distilasi fraksionasi", "filtrasi"], "jawab": "distilasi fraksionasi", "bahas": "Distilasi bertingkat (fraksionasi) memisahkan fraksi minyak bumi berdasarkan perbedaan titik didih."},
    {"bab": "bab7", "level": "Level 3", "tanya": "Gas beracun hasil pembakaran tidak sempurna minyak bumi yang mengikat hemoglobin adalah ....", "opsi": ["NO₂", "CO₂", "CO", "SO₂", "CH₄"], "jawab": "CO", "bahas": "Gas karbon monoksida (CO) memiliki daya ikat terhadap hemoglobin 200 kali lebih kuat dibandingkan oksigen."},
    {"bab": "bab7", "level": "Level 4", "tanya": "Jika bensin berkadar 35% n-heptana dan 65% isooktana, bilangan oktannya adalah ....", "opsi": ["30", "35", "65", "75", "80"], "jawab": "65", "bahas": "Bilangan oktan = persentase volume isooktana = 65."}
]

DEFAULT_DB = {
    "student": {
        "name": "Siswa Kelas X",
        "xp": 150,
        "level": 2,
        "stars": 6,
        "badges": ["🧪 Penjelajah Awal"],
        "completed_chapters": [],
        "quiz_history": [],
        "tutor_notes": ["Mulai dari Bab 1 (Struktur Atom) dan kerjakan simulasi Atom Builder."]
    },
    "sources": DEFAULT_SOURCES,
    "chapters": DEFAULT_CHAPTERS,
    "questions": DEFAULT_QUESTIONS
}

def load_db():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return DEFAULT_DB.copy()
    return DEFAULT_DB.copy()

def save_db(db):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)

if "db" not in st.session_state:
    st.session_state.db = load_db()

db = st.session_state.db

def add_xp(amount, reason=""):
    db["student"]["xp"] += amount
    db["student"]["level"] = 1 + (db["student"]["xp"] // 150)
    db["student"]["stars"] = db["student"]["xp"] // 25
    if db["student"]["xp"] >= 300 and "🏅 Ahli Atom" not in db["student"]["badges"]:
        db["student"]["badges"].append("🏅 Ahli Atom")
    if db["student"]["xp"] >= 600 and "🚀 Master Stoikiometri" not in db["student"]["badges"]:
        db["student"]["badges"].append("🚀 Master Stoikiometri")
    save_db(db)

# Data unsur periodik untuk simulasi & game
ELEMENTS = [
    {"Z": 1, "sym": "H", "name": "Hidrogen", "mass": 1.008, "group": "IA", "period": 1, "cat": "Nonlogam", "conf": "1"},
    {"Z": 2, "sym": "He", "name": "Helium", "mass": 4.003, "group": "VIIIA", "period": 1, "cat": "Gas Mulia", "conf": "2"},
    {"Z": 3, "sym": "Li", "name": "Litium", "mass": 6.94, "group": "IA", "period": 2, "cat": "Logam Alkali", "conf": "2, 1"},
    {"Z": 4, "sym": "Be", "name": "Berilium", "mass": 9.012, "group": "IIA", "period": 2, "cat": "Alkali Tanah", "conf": "2, 2"},
    {"Z": 5, "sym": "B", "name": "Boron", "mass": 10.81, "group": "IIIA", "period": 2, "cat": "Metaloid", "conf": "2, 3"},
    {"Z": 6, "sym": "C", "name": "Karbon", "mass": 12.011, "group": "IVA", "period": 2, "cat": "Nonlogam", "conf": "2, 4"},
    {"Z": 7, "sym": "N", "name": "Nitrogen", "mass": 14.007, "group": "VA", "period": 2, "cat": "Nonlogam", "conf": "2, 5"},
    {"Z": 8, "sym": "O", "name": "Oksigen", "mass": 15.999, "group": "VIA", "period": 2, "cat": "Nonlogam", "conf": "2, 6"},
    {"Z": 9, "sym": "F", "name": "Fluorin", "mass": 18.998, "group": "VIIA", "period": 2, "cat": "Halogen", "conf": "2, 7"},
    {"Z": 10, "sym": "Ne", "name": "Neon", "mass": 20.18, "group": "VIIIA", "period": 2, "cat": "Gas Mulia", "conf": "2, 8"},
    {"Z": 11, "sym": "Na", "name": "Natrium", "mass": 22.99, "group": "IA", "period": 3, "cat": "Logam Alkali", "conf": "2, 8, 1"},
    {"Z": 12, "sym": "Mg", "name": "Magnesium", "mass": 24.305, "group": "IIA", "period": 3, "cat": "Alkali Tanah", "conf": "2, 8, 2"},
    {"Z": 13, "sym": "Al", "name": "Aluminium", "mass": 26.982, "group": "IIIA", "period": 3, "cat": "Logam", "conf": "2, 8, 3"},
    {"Z": 14, "sym": "Si", "name": "Silikon", "mass": 28.085, "group": "IVA", "period": 3, "cat": "Metaloid", "conf": "2, 8, 4"},
    {"Z": 15, "sym": "P", "name": "Fosforus", "mass": 30.974, "group": "VA", "period": 3, "cat": "Nonlogam", "conf": "2, 8, 5"},
    {"Z": 16, "sym": "S", "name": "Belerang", "mass": 32.06, "group": "VIA", "period": 3, "cat": "Nonlogam", "conf": "2, 8, 6"},
    {"Z": 17, "sym": "Cl", "name": "Klorin", "mass": 35.45, "group": "VIIA", "period": 3, "cat": "Halogen", "conf": "2, 8, 7"},
    {"Z": 18, "sym": "Ar", "name": "Argon", "mass": 39.948, "group": "VIIIA", "period": 3, "cat": "Gas Mulia", "conf": "2, 8, 8"},
    {"Z": 19, "sym": "K", "name": "Kalium", "mass": 39.098, "group": "IA", "period": 4, "cat": "Logam Alkali", "conf": "2, 8, 8, 1"},
    {"Z": 20, "sym": "Ca", "name": "Kalsium", "mass": 40.078, "group": "IIA", "period": 4, "cat": "Alkali Tanah", "conf": "2, 8, 8, 2"},
]

CHEMQUEST_ARCADE_HTML = '<!DOCTYPE html>\n<html lang="id">\n<head>\n<meta charset="UTF-8" />\n<meta name="viewport" content="width=device-width, initial-scale=1.0" />\n<title>SIPA STUDY — ChemQuest Arcade</title>\n<style>\n  * { box-sizing: border-box; font-family: system-ui, -apple-system, sans-serif; }\n  body { margin: 0; background: #0b1120; color: #f8fafc; }\n  .wrap { max-width: 980px; margin: 0 auto; padding: 14px; }\n  .top { display: flex; flex-wrap: wrap; gap: 10px; justify-content: space-between; align-items: center;\n         background: #111c33; border: 1px solid #1e3a5f; border-radius: 14px; padding: 12px 16px; }\n  .brand { font-weight: 800; font-size: 1.05rem; color: #38bdf8; }\n  .stats { display: flex; gap: 8px; flex-wrap: wrap; font-size: 0.85rem; }\n  .pill { background: #0f172a; border: 1px solid #334155; padding: 5px 10px; border-radius: 999px; }\n  .tabs { display: flex; flex-wrap: wrap; gap: 8px; margin: 12px 0; }\n  button { background: #1e293b; color: #f8fafc; border: 1px solid #38bdf855; border-radius: 10px;\n           padding: 8px 12px; font-weight: 600; cursor: pointer; font-size: 0.86rem; }\n  button:hover { background: #0284c7; border-color: #38bdf8; }\n  button.active { background: #0369a1; border-color: #7dd3fc; }\n  .panel { background: #111c33; border: 1px solid #1e3a5f; border-radius: 14px; padding: 14px; }\n  .qbox { background: #0f172a; border-left: 4px solid #38bdf8; padding: 12px; border-radius: 10px; margin-bottom: 10px; }\n  .opts { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 8px; margin-top: 8px; }\n  .msg { margin-top: 10px; padding: 10px 12px; border-radius: 10px; font-size: 0.9rem; }\n  .ok { background: #052e16; border: 1px solid #22c55e; color: #bbf7d0; }\n  .err { background: #450a0a; border: 1px solid #ef4444; color: #fecaca; }\n  canvas { width: 100%; max-height: 360px; background: #070d19; border: 1px solid #1e3a5f; border-radius: 12px; display: block; }\n  .grid2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 10px; }\n  input, select, textarea { width: 100%; background: #0f172a; color: #f8fafc; border: 1px solid #334155;\n                            border-radius: 8px; padding: 8px; margin-top: 4px; font-size: 0.88rem; }\n  .card { background: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 10px; margin-bottom: 8px; }\n  .muted { color: #94a3b8; font-size: 0.82rem; }\n</style>\n</head>\n<body>\n<div class="wrap">\n  <div class="top">\n    <div class="brand">🧪 SIPA STUDY — ChemQuest Arcade</div>\n    <div class="stats">\n      <div class="pill">⭐ XP: <span id="xpVal">0</span></div>\n      <div class="pill">🔥 Streak: <span id="streakVal">0</span></div>\n      <div class="pill">📚 Soal: <span id="qCount">0</span></div>\n    </div>\n  </div>\n\n  <div class="tabs">\n    <button class="active" onclick="switchTab(\'dash\', this)">🏃 Chem Dash (Gate Runner)</button>\n    <button onclick="switchTab(\'match\', this)">⚗️ Alchemy Match</button>\n    <button onclick="switchTab(\'memory\', this)">🃏 Chem Memory</button>\n    <button onclick="switchTab(\'cms\', this)">➕ Kelola Materi & Soal</button>\n  </div>\n\n  <div id="tab-dash" class="panel">\n    <div class="qbox">\n      <div class="muted">GERBANG TERKUNCI — Jawab soal untuk membuka jalan & melaju!</div>\n      <div id="dashQ" style="font-weight:700; margin-top:4px;"></div>\n      <div id="dashOpts" class="opts"></div>\n    </div>\n    <canvas id="dashCanvas" width="900" height="320"></canvas>\n    <div style="display:flex; gap:8px; margin-top:10px; flex-wrap:wrap;">\n      <button onclick="toggleExplain(\'dashExp\')">💡 Penjelasan Konsep</button>\n      <button onclick="nextDashQ()">⏭️ Soal Baru</button>\n    </div>\n    <div id="dashExp" class="msg" style="display:none; background:#0f172a; border:1px solid #38bdf8;"></div>\n    <div id="dashMsg"></div>\n  </div>\n\n  <div id="tab-match" class="panel" style="display:none;">\n    <h3>⚗️ Alchemy Match — Cocokkan Simbol / Rumus dengan Pasangannya</h3>\n    <p class="muted">Klik satu kartu di kiri dan satu kartu pasangannya di kanan.</p>\n    <div class="grid2">\n      <div id="matchLeft"></div>\n      <div id="matchRight"></div>\n    </div>\n    <div style="margin-top:10px;"><button onclick="initMatch()">🔄 Acak Ulang</button></div>\n    <div id="matchMsg"></div>\n  </div>\n\n  <div id="tab-memory" class="panel" style="display:none;">\n    <h3>🃏 Chem Memory Flip</h3>\n    <p class="muted">Temukan pasangan konsep kimia yang sama.</p>\n    <div id="memGrid" class="opts"></div>\n    <div style="margin-top:10px;"><button onclick="initMemory()">🔄 Mulai Ulang</button></div>\n    <div id="memMsg"></div>\n  </div>\n\n  <div id="tab-cms" class="panel" style="display:none;">\n    <h3>➕ Tambah / Hapus Soal (Otomatis Memperbarui Game)</h3>\n    <div class="grid2">\n      <div>\n        <label class="muted">Pertanyaan</label>\n        <input id="newQ" placeholder="Contoh: Nomor atom Karbon (C) adalah..." />\n      </div>\n      <div>\n        <label class="muted">Jawaban Benar</label>\n        <input id="newA" placeholder="Contoh: 6" />\n      </div>\n      <div>\n        <label class="muted">Pengecoh (pisahkan koma)</label>\n        <input id="newWrong" placeholder="4, 8, 12" />\n      </div>\n      <div>\n        <label class="muted">Penjelasan</label>\n        <input id="newExp" placeholder="Karbon memiliki 6 proton sehingga Z = 6." />\n      </div>\n    </div>\n    <div style="margin-top:10px; display:flex; gap:8px;">\n      <button onclick="addQuestion()">💾 Simpan Soal</button>\n      <button onclick="resetQuestions()">♻️ Reset Default</button>\n    </div>\n    <div id="qList" style="margin-top:12px;"></div>\n  </div>\n</div>\n\n<script>\nconst DEFAULT_QS = [\n  { q: "Inti atom terdiri atas partikel apa saja?", a: "Proton dan neutron", wrong: ["Elektron saja", "Proton dan elektron", "Neutron dan elektron"], exp: "Inti atom (nukleon) tersusun atas proton (+) dan neutron (netral)." },\n  { q: "Unsur dengan konfigurasi elektron 2, 8, 7 berada di golongan?", a: "VIIA (Halogen)", wrong: ["IA (Alkali)", "IIA (Alkali Tanah)", "VIIIA (Gas Mulia)"], exp: "Elektron valensi = 7, sehingga terletak pada golongan VIIA (Halogen)." },\n  { q: "Senyawa ionik terbentuk dari ikatan antara...", a: "Logam dan nonlogam", wrong: ["Sesama nonlogam", "Sesama logam", "Gas mulia"], exp: "Ikatan ion terjadi melalui serah terima elektron antara atom logam dan nonlogam." },\n  { q: "Bilangan oksidasi Cl dalam HClO₄ adalah...", a: "+7", wrong: ["-1", "+1", "+5"], exp: "(+1) + Cl + 4(-2) = 0 → Cl = +7." },\n  { q: "Rumus umum golongan alkuna adalah...", a: "CₙH₂ₙ₋₂", wrong: ["CₙH₂ₙ₊₂", "CₙH₂ₙ", "CₙHₙ"], exp: "Alkuna memiliki ikatan rangkap tiga dengan rumus umum CₙH₂ₙ₋₂." }\n];\n\nconst PAIRS = [\n  ["Na", "Natrium"], ["K", "Kalium"], ["Cl", "Klorin"],\n  ["Fe", "Besi"], ["Cu", "Tembaga"], ["H₂O", "Air"]\n];\n\nlet state = {\n  xp: Number(localStorage.getItem("sipa_xp") || 0),\n  streak: Number(localStorage.getItem("sipa_streak") || 0),\n  qs: JSON.parse(localStorage.getItem("sipa_qs") || "null") || DEFAULT_QS,\n  runnerX: 90,\n  targetX: 90,\n  gateOpen: false,\n  currentQ: null\n};\n\nfunction saveState() {\n  localStorage.setItem("sipa_xp", state.xp);\n  localStorage.setItem("sipa_streak", state.streak);\n  localStorage.setItem("sipa_qs", JSON.stringify(state.qs));\n  document.getElementById("xpVal").textContent = state.xp;\n  document.getElementById("streakVal").textContent = state.streak;\n  document.getElementById("qCount").textContent = state.qs.length;\n}\n\nfunction switchTab(name, btn) {\n  ["dash", "match", "memory", "cms"].forEach(t => {\n    document.getElementById("tab-" + t).style.display = (t === name) ? "block" : "none";\n  });\n  document.querySelectorAll(".tabs button").forEach(b => b.classList.remove("active"));\n  if (btn) btn.classList.add("active");\n  if (name === "cms") renderCMS();\n}\n\nfunction toggleExplain(id) {\n  const el = document.getElementById(id);\n  el.style.display = (el.style.display === "none") ? "block" : "none";\n}\n\nfunction shuffle(arr) {\n  const a = arr.slice();\n  for (let i = a.length - 1; i > 0; i--) {\n    const j = Math.floor(Math.random() * (i + 1));\n    [a[i], a[j]] = [a[j], a[i]];\n  }\n  return a;\n}\n\nfunction nextDashQ() {\n  state.currentQ = state.qs[Math.floor(Math.random() * state.qs.length)];\n  state.gateOpen = false;\n  state.targetX = 90;\n  document.getElementById("dashQ").textContent = state.currentQ.q;\n  document.getElementById("dashExp").textContent = "💡 " + state.currentQ.exp;\n  document.getElementById("dashExp").style.display = "none";\n  document.getElementById("dashMsg").innerHTML = "";\n  const opts = shuffle([state.currentQ.a, ...state.currentQ.wrong.slice(0, 3)]);\n  const wrap = document.getElementById("dashOpts");\n  wrap.innerHTML = "";\n  opts.forEach(o => {\n    const b = document.createElement("button");\n    b.textContent = o;\n    b.onclick = () => checkDash(o);\n    wrap.appendChild(b);\n  });\n}\n\nfunction checkDash(ans) {\n  const msg = document.getElementById("dashMsg");\n  if (ans === state.currentQ.a) {\n    state.xp += 15;\n    state.streak += 1;\n    state.gateOpen = true;\n    state.targetX = 780;\n    saveState();\n    msg.className = "msg ok";\n    msg.textContent = "✅ Benar! Gerbang terbuka, pelari melaju (+15 XP). " + state.currentQ.exp;\n    setTimeout(() => { state.runnerX = 90; state.targetX = 90; nextDashQ(); }, 1800);\n  } else {\n    state.streak = 0;\n    state.gateOpen = false;\n    saveState();\n    msg.className = "msg err";\n    msg.textContent = "❌ Terkunci! Pelari tidak bisa bergerak. Jawaban benar: " + state.currentQ.a + " — " + state.currentQ.exp;\n  }\n}\n\nfunction drawDash() {\n  const c = document.getElementById("dashCanvas");\n  const ctx = c.getContext("2d");\n  ctx.clearRect(0, 0, c.width, c.height);\n  // Track\n  ctx.fillStyle = "#1e293b";\n  ctx.fillRect(0, 210, c.width, 70);\n  // Gate\n  ctx.fillStyle = state.gateOpen ? "#22c55e" : "#ef4444";\n  ctx.fillRect(620, 90, 18, 130);\n  ctx.fillStyle = "#f8fafc";\n  ctx.font = "bold 13px sans-serif";\n  ctx.fillText(state.gateOpen ? "OPEN" : "LOCKED", 603, 80);\n  // Runner\n  state.runnerX += (state.targetX - state.runnerX) * 0.08;\n  ctx.fillStyle = "#38bdf8";\n  ctx.beginPath();\n  ctx.arc(state.runnerX, 185, 22, 0, Math.PI * 2);\n  ctx.fill();\n  ctx.fillStyle = "#0b1120";\n  ctx.fillText("RUN", state.runnerX - 13, 190);\n  requestAnimationFrame(drawDash);\n}\n\nlet selL = null, selR = null, matchedCount = 0;\nfunction initMatch() {\n  selL = null; selR = null; matchedCount = 0;\n  document.getElementById("matchMsg").innerHTML = "";\n  const left = document.getElementById("matchLeft");\n  const right = document.getElementById("matchRight");\n  left.innerHTML = ""; right.innerHTML = "";\n  shuffle(PAIRS).forEach(([k, v]) => {\n    const b = document.createElement("button");\n    b.textContent = k; b.style.width = "100%"; b.style.marginBottom = "6px";\n    b.onclick = () => { selL = { k, v, b }; evalMatch(); };\n    left.appendChild(b);\n  });\n  shuffle(PAIRS).forEach(([k, v]) => {\n    const b = document.createElement("button");\n    b.textContent = v; b.style.width = "100%"; b.style.marginBottom = "6px";\n    b.onclick = () => { selR = { k, v, b }; evalMatch(); };\n    right.appendChild(b);\n  });\n}\nfunction evalMatch() {\n  if (!selL || !selR) return;\n  const msg = document.getElementById("matchMsg");\n  if (selL.v === selR.v) {\n    selL.b.disabled = true; selR.b.disabled = true;\n    selL.b.style.background = "#166534"; selR.b.style.background = "#166534";\n    matchedCount++;\n    state.xp += 10; saveState();\n    msg.className = "msg ok";\n    msg.textContent = `✅ Cocok! ${selL.k} = ${selR.v} (+10 XP)`;\n  } else {\n    msg.className = "msg err";\n    msg.textContent = "❌ Belum cocok, coba pasangan lain.";\n  }\n  selL = null; selR = null;\n}\n\nlet memOpen = [], memSolved = 0;\nfunction initMemory() {\n  memOpen = []; memSolved = 0;\n  document.getElementById("memMsg").innerHTML = "";\n  const cards = shuffle([...PAIRS.slice(0, 4).map(p => p[0]), ...PAIRS.slice(0, 4).map(p => p[0])]);\n  const map = Object.fromEntries(PAIRS);\n  const grid = document.getElementById("memGrid");\n  grid.innerHTML = "";\n  cards.forEach((sym, idx) => {\n    const b = document.createElement("button");\n    b.textContent = "?";\n    b.dataset.sym = sym;\n    b.onclick = () => {\n      if (b.disabled || memOpen.includes(b)) return;\n      b.textContent = sym + " (" + map[sym] + ")";\n      memOpen.push(b);\n      if (memOpen.length === 2) {\n        const [a, c] = memOpen;\n        if (a.dataset.sym === c.dataset.sym) {\n          a.disabled = c.disabled = true;\n          a.style.background = c.style.background = "#166534";\n          memSolved++; state.xp += 15; saveState();\n          document.getElementById("memMsg").className = "msg ok";\n          document.getElementById("memMsg").textContent = "🎉 Pasangan ditemukan! +15 XP";\n          memOpen = [];\n        } else {\n          setTimeout(() => { a.textContent = "?"; c.textContent = "?"; memOpen = []; }, 650);\n        }\n      }\n    };\n    grid.appendChild(b);\n  });\n}\n\nfunction addQuestion() {\n  const q = document.getElementById("newQ").value.trim();\n  const a = document.getElementById("newA").value.trim();\n  const wrong = document.getElementById("newWrong").value.split(",").map(s => s.trim()).filter(Boolean);\n  const exp = document.getElementById("newExp").value.trim() || "Penjelasan konsep kimia.";\n  if (!q || !a || wrong.length < 1) return alert("Lengkapi pertanyaan, jawaban benar, dan minimal 1 pengecoh.");\n  state.qs.push({ q, a, wrong, exp });\n  saveState(); renderCMS(); nextDashQ();\n  document.getElementById("newQ").value = "";\n  document.getElementById("newA").value = "";\n  document.getElementById("newWrong").value = "";\n  document.getElementById("newExp").value = "";\n}\n\nfunction resetQuestions() {\n  state.qs = DEFAULT_QS.slice();\n  saveState(); renderCMS(); nextDashQ();\n}\n\nfunction renderCMS() {\n  const list = document.getElementById("qList");\n  list.innerHTML = "";\n  state.qs.forEach((item, i) => {\n    const div = document.createElement("div");\n    div.className = "card";\n    div.innerHTML = `<strong>${i+1}. ${item.q}</strong><div class="muted">Jawaban: ${item.a}</div>`;\n    const del = document.createElement("button");\n    del.textContent = "Hapus"; del.style.marginTop = "6px";\n    del.onclick = () => { state.qs.splice(i, 1); saveState(); renderCMS(); nextDashQ(); };\n    div.appendChild(del);\n    list.appendChild(div);\n  });\n}\n\nsaveState();\nnextDashQ();\ninitMatch();\ninitMemory();\ndrawDash();\n</script>\n</body>\n</html>\n'

# ==========================================
# NAVIGASI SIDEBAR
# ==========================================
with st.sidebar:
    st.markdown("## 🧪 **SIPA STUDY**")
    st.caption("Study Smart, Play More, Understand Better.")
    st.divider()
    
    menu = st.radio(
        "Menu Navigasi",
        [
            "🏠 Beranda & Dashboard Siswa",
            "📚 Materi Pembelajaran",
            "🔬 Simulasi & Visualisasi",
            "🎮 Game Edukasi Hybrid",
            "📝 Latihan & Evaluasi",
            "👨‍🏫 Dashboard Tutor",
            "📂 Sumber & Backup (CMS)"
        ]
    )
    
    st.divider()
    st.markdown(f"**👤 {db['student']['name']}**")
    col_a, col_b = st.columns(2)
    col_a.metric("Level", db["student"]["level"])
    col_b.metric("XP", db["student"]["xp"])
    st.progress(min((db["student"]["xp"] % 150) / 150.0, 1.0), text="Menuju Level Berikutnya")
    st.caption(f"⭐ {db['student']['stars']} Bintang | 📚 {len(db['chapters'])} Modul")

# ==========================================
# 1. BERANDA & DASHBOARD SISWA
# ==========================================
if menu == "🏠 Beranda & Dashboard Siswa":
    st.markdown("""
    <div class="main-header">
        <h1>🧪 SIPA STUDY — Kimia SMA Kelas X</h1>
        <p>Study Smart, Play More, Understand Better. Platform Pembelajaran Interaktif & Game Edukasi Kurikulum Merdeka (Fase E).</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="metric-card"><div class="metric-val">{db["student"]["xp"]}</div><div class="metric-label">Total XP</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><div class="metric-val">Lv. {db["student"]["level"]}</div><div class="metric-label">Level Belajar</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric-card"><div class="metric-val">{len(db["student"]["completed_chapters"])}/{len(db["chapters"])}</div><div class="metric-label">Bab Tuntas</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="metric-card"><div class="metric-val">{len(db["questions"])}</div><div class="metric-label">Bank Soal</div></div>', unsafe_allow_html=True)

    st.write("")
    col_left, col_right = st.columns([1.4, 1])

    with col_left:
        st.subheader("📈 Grafik Perkembangan Nilai Kuis")
        if db["student"]["quiz_history"]:
            df_hist = pd.DataFrame(db["student"]["quiz_history"])
            fig = px.line(
                df_hist, x="tanggal", y="skor", color="bab",
                markers=True, title="Riwayat Skor Evaluasi per Sesi",
                color_discrete_sequence=px.colors.qualitative.Prism
            )
            fig.update_layout(yaxis_range=[0, 105], height=320, margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Belum ada riwayat evaluasi. Kerjakan kuis di menu **Latihan & Evaluasi** untuk melihat grafik perkembangan nilai!")

        st.subheader("🗺️ Status Penguasaan Materi")
        for ch in db["chapters"]:
            done = ch["id"] in db["student"]["completed_chapters"]
            status_txt = "✅ Tuntas" if done else "⏳ Belum Tuntas"
            st.markdown(f"""
            <div class="chapter-card">
                <span class="badge-kurmer">{ch['kategori']}</span>
                <strong>{ch['judul']}</strong> — <span style="float:right; font-weight:600; color:{'#16a34a' if done else '#d97706'}">{status_txt}</span>
                <p style="font-size:0.85rem; color:#475569; margin:0.35rem 0 0 0;">{ch['cp_tujuan']}</p>
            </div>
            """, unsafe_allow_html=True)

    with col_right:
        st.subheader("🏅 Badge Penghargaan")
        for b in db["student"]["badges"]:
            st.success(b)
        
        st.subheader("📝 Catatan dari Tutor")
        for note in db["student"]["tutor_notes"]:
            st.info(f"💬 {note}")

        st.subheader("👤 Ubah Nama Siswa")
        new_name = st.text_input("Nama Lengkap", value=db["student"]["name"])
        if st.button("Simpan Profil"):
            db["student"]["name"] = new_name
            save_db(db)
            st.success("Nama siswa berhasil diperbarui!")
            st.rerun()

# ==========================================
# 2. MATERI PEMBELAJARAN
# ==========================================
elif menu == "📚 Materi Pembelajaran":
    st.markdown("## 📚 Materi Pembelajaran Kimia Kelas X")
    st.caption("Bersumber dari buku *Memahami Kimia Kelas X* (Irvan Permana, 2009) & Suplemen CP Fase E Kurikulum Merdeka.")

    ch_titles = [c["judul"] for c in db["chapters"]]
    selected_title = st.selectbox("Pilih Bab / Modul:", ch_titles)
    ch = next(c for c in db["chapters"] if c["judul"] == selected_title)
    src = next((s for s in db["sources"] if s["id"] == ch["sumber_id"]), {"title": "Sumber Kustom", "author": "-", "year": "-"})

    st.markdown(f"""
    <span class="badge-kurmer">{ch['kategori']}</span>
    <span class="badge-source">📖 Sumber: {src['title']} ({src['author']}, {src['year']}) • Hlm. {ch['halaman_buku']}</span>
    """, unsafe_allow_html=True)
    st.write("")

    t1, t2, t3, t4, t5 = st.tabs(["1. Pengantar", "2. Teori Lengkap", "3. Kehidupan Sehari-hari", "4. Contoh Soal", "5. Rangkuman"])
    with t1:
        st.markdown(f"### 🎯 Tujuan Pembelajaran\n{ch['cp_tujuan']}")
        st.markdown(f"### 💡 Gambaran Umum\n{ch['pengantar']}")
    with t2:
        st.markdown(ch["teori_lengkap"])
    with t3:
        st.markdown(ch["contoh_harian"])
    with t4:
        cs = ch["contoh_soal"]
        st.markdown(f"**Soal:** {cs['soal']}")
        with st.expander("Lihat Langkah Penyelesaian & Jawaban", expanded=True):
            st.write(f"**Diketahui:** {cs['diketahui']}")
            st.write(f"**Ditanyakan:** {cs['ditanyakan']}")
            st.write(f"**Rumus / Prinsip:** {cs['rumus']}")
            st.info(f"**Langkah:**\n{cs['langkah']}")
            st.success(f"**Jawaban:** {cs['jawaban']}")
    with t5:
        st.markdown(ch["rangkuman"])

    st.divider()
    if ch["id"] not in db["student"]["completed_chapters"]:
        if st.button("✅ Tandai Bab Ini Sudah Dipelajari (+30 XP)", type="primary"):
            db["student"]["completed_chapters"].append(ch["id"])
            add_xp(30, f"Menyelesaikan {ch['judul']}")
            st.success("Hebat! +30 XP ditambahkan ke profilmu.")
            st.rerun()
    else:
        st.success("🎉 Bab ini sudah ditandai Tuntas!")

# ==========================================
# 3. SIMULASI & VISUALISASI INTERAKTIF
# ==========================================
elif menu == "🔬 Simulasi & Visualisasi":
    st.markdown("## 🔬 Laboratorium Simulasi & Visualisasi")
    sim_tab = st.tabs(["⚛️ Atom Builder (Bohr)", "🧪 Periodic Explorer", "⚗️ Kalkulator Mol & Stoikiometri"])

    with sim_tab[0]:
        st.subheader("Simulasi Menyusun Atom (Model Kulit Bohr)")
        col1, col2 = st.columns([1, 1.3])
        with col1:
            p = st.slider("Jumlah Proton (p⁺) — Menentukan Unsur", 1, 20, 11)
            n = st.slider("Jumlah Neutron (n⁰)", 0, 24, 12)
            e = st.slider("Jumlah Elektron (e⁻)", 1, 20, 11)
            
            el = ELEMENTS[p - 1]
            muatan = p - e
            muatan_str = "Netral" if muatan == 0 else (f"+{muatan} (Kation)" if muatan > 0 else f"{muatan} (Anion)")
            
            # Hitung konfigurasi kulit Bohr
            sisa = e
            k = min(sisa, 2); sisa -= k
            l = min(sisa, 8); sisa -= l
            m = min(sisa, 8) if sisa <= 10 else min(sisa, 18); sisa -= m
            nn = max(sisa, 0)
            shells = [x for x in [k, l, m, nn] if x > 0]
            
            st.markdown(f"""
            <div class="element-box">
                <div style="font-size:0.9rem; color:#38bdf8;">Z = {p} | A = {p+n}</div>
                <div style="font-size:3rem; font-weight:800;">{el['sym']}</div>
                <div style="font-size:1.2rem; font-weight:600;">{el['name']}</div>
                <div style="font-size:0.85rem; color:#94a3b8; margin-top:0.5rem;">Muatan: {muatan_str}</div>
                <div style="font-size:0.9rem; color:#facc15; margin-top:0.25rem;">Konfigurasi: {', '.join(map(str, shells))}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            fig = go.Figure()
            # Inti atom
            fig.add_trace(go.Scatter(
                x=[0], y=[0], mode="markers+text",
                marker=dict(size=38, color="#ef4444", line=dict(color="#fca5a5", width=3)),
                text=[f"{p}p<br>{n}n"], textfont=dict(color="white", size=10),
                name="Inti Atom"
            ))
            # Lintasan kulit & elektron
            theta_ring = np.linspace(0, 2 * np.pi, 100)
            for idx, count in enumerate(shells):
                r = (idx + 1) * 1.4
                fig.add_trace(go.Scatter(
                    x=r * np.cos(theta_ring), y=r * np.sin(theta_ring),
                    mode="lines", line=dict(color="#38bdf8", width=1.5, dash="dot"),
                    hoverinfo="skip", showlegend=False
                ))
                angles = np.linspace(0, 2 * np.pi, count, endpoint=False)
                fig.add_trace(go.Scatter(
                    x=r * np.cos(angles), y=r * np.sin(angles),
                    mode="markers", marker=dict(size=14, color="#3b82f6", line=dict(color="white", width=2)),
                    name=f"Kulit {['K','L','M','N'][idx]} ({count} e⁻)"
                ))
            fig.update_layout(
                xaxis=dict(visible=False, range=[-6.2, 6.2]),
                yaxis=dict(visible=False, range=[-6.2, 6.2], scaleanchor="x"),
                height=420, margin=dict(l=0, r=0, t=20, b=0),
                plot_bgcolor="#0f172a", paper_bgcolor="#0f172a",
                legend=dict(font=dict(color="white"), orientation="h", y=-0.05)
            )
            st.plotly_chart(fig, use_container_width=True)

    with sim_tab[1]:
        st.subheader("Penjelajah Unsur (Nomor Atom 1–20)")
        df_el = pd.DataFrame(ELEMENTS)
        st.dataframe(
            df_el.rename(columns={"Z": "No. Atom", "sym": "Simbol", "name": "Nama Unsur", "mass": "Ar", "group": "Golongan", "period": "Periode", "cat": "Kategori", "conf": "Konfigurasi"}),
            use_container_width=True, hide_index=True
        )

    with sim_tab[2]:
        st.subheader("Kalkulator Jembatan Mol (Stoikiometri)")
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            massa = st.number_input("Massa zat (gram)", min_value=0.0, value=18.0, step=1.0)
            mr = st.number_input("Massa Molar (Ar / Mr)", min_value=1.0, value=18.0, step=1.0)
        with col_m2:
            mol = massa / mr
            partikel = mol * 6.02e23
            vol_stp = mol * 22.4
            st.metric("Jumlah Mol (n)", f"{mol:.4f} mol")
            st.metric("Jumlah Partikel (L = 6,02×10²³)", f"{partikel:.2e} partikel")
            st.metric("Volume Gas STP (0°C, 1 atm)", f"{vol_stp:.3f} Liter")

# ==========================================
# 4. GAME EDUKASI HYBRID
# ==========================================
elif menu == "🎮 Game Edukasi Hybrid":
    st.markdown("## 🎮 Arena Game Edukasi SIPA STUDY")
    g_tabs = st.tabs(["🕹️ ChemQuest Arcade (HTML5)", "⚡ Quiz Battle", "🔗 Matching Game", "🕵️ Chemistry Detective"])

    with g_tabs[1]:
        st.info("Mainkan **Chem Dash (Gate Runner)** — pelari berhenti di gerbang sampai soal dijawab benar — beserta **Alchemy Match**, **Chem Memory**, dan **CMS Soal**.")
        components.html(CHEMQUEST_ARCADE_HTML, height=760, scrolling=True)


    with g_tabs[1]:
        st.subheader("⚡ Chemistry Quiz Battle")
        st.caption("Jawab tantangan cepat dan raih +15 XP untuk setiap jawaban benar!")
        if "battle_q" not in st.session_state:
            st.session_state.battle_q = random.choice(db["questions"])
            st.session_state.battle_answered = False

        q = st.session_state.battle_q
        st.markdown(f"**[{q['level']}]** {q['tanya']}")
        ans = st.radio("Pilih jawabanmu:", q["opsi"], key="battle_radio")
        col_b1, col_b2 = st.columns(2)
        with col_b1:
            if st.button("🚀 Kunci Jawaban", disabled=st.session_state.battle_answered):
                st.session_state.battle_answered = True
                if ans == q["jawab"]:
                    st.success(f"✅ BENAR! +15 XP\n\n**Pembahasan:** {q['bahas']}")
                    add_xp(15, "Quiz Battle")
                else:
                    st.error(f"❌ Belum tepat. Jawaban benar: **{q['jawab']}**\n\n**Pembahasan:** {q['bahas']}")
        with col_b2:
            if st.button("⏭️ Soal Berikutnya"):
                st.session_state.battle_q = random.choice(db["questions"])
                st.session_state.battle_answered = False
                st.rerun()

    with g_tabs[2]:
        st.subheader("🔗 Matching Game: Simbol & Nama Unsur")
        pairs = [
            ("Na", "Natrium"), ("K", "Kalium"), ("Cl", "Klorin"),
            ("Fe", "Besi"), ("Cu", "Tembaga"), ("S", "Belerang")
        ]
        target_sym, target_name = random.choice(pairs) if "match_pair" not in st.session_state else st.session_state.match_pair
        if "match_pair" not in st.session_state:
            st.session_state.match_pair = (target_sym, target_name)

        st.markdown(f"Cocokkan simbol unsur **`{st.session_state.match_pair[0]}`** dengan nama unsurnya:")
        all_names = [p[1] for p in pairs]
        pick = st.selectbox("Pilih Nama Unsur:", all_names)
        if st.button("Cek Pasangan (+10 XP)"):
            if pick == st.session_state.match_pair[1]:
                st.success(f"🎉 Tepat! `{st.session_state.match_pair[0]}` adalah **{pick}**. +10 XP!")
                add_xp(10, "Matching Game")
                del st.session_state.match_pair
            else:
                st.warning("Coba lagi! Perhatikan kembali tabel periodik.")

    with g_tabs[3]:
        st.subheader("🕵️ Chemistry Detective: Pecahkan Kasus")
        st.info("🔍 **Kasus:** Sebuah cairan bening di laboratorium diuji dengan alat uji elektrolit. Lampu **tidak menyala**, tetapi di sekitar elektrode muncul **sedikit gelembung gas**. Cairan berbau tajam khas cuka.")
        det_ans = st.radio("Identifikasi jenis larutan & senyawanya:", [
            "Elektrolit kuat — NaCl",
            "Elektrolit lemah — CH₃COOH (asam cuka)",
            "Non-elektrolit — C₁₂H₂₂O₁₁ (larutan gula)"
        ])
        if st.button("🔎 Ungkap Kasus (+25 XP)"):
            if "CH₃COOH" in det_ans:
                st.success("🏆 Kasus Terpecahkan! Asam cuka (CH₃COOH) adalah elektrolit lemah yang terionisasi sebagian di dalam air (0 < α < 1).")
                add_xp(25, "Chemistry Detective")
            else:
                st.error("Petunjuk belum cocok! Ingat: muncul sedikit gelembung menandakan ada sedikit ion bebas (elektrolit lemah).")

# ==========================================
# 5. LATIHAN & EVALUASI
# ==========================================
elif menu == "📝 Latihan & Evaluasi":
    st.markdown("## 📝 Latihan Soal & Evaluasi Otomatis")
    bab_map = {c["id"]: c["judul"] for c in db["chapters"]}
    pilihan_bab = st.selectbox("Filter Bab:", ["Semua Bab"] + list(bab_map.values()))
    
    if pilihan_bab == "Semua Bab":
        q_list = db["questions"]
    else:
        b_id = [k for k, v in bab_map.items() if v == pilihan_bab][0]
        q_list = [q for q in db["questions"] if q["bab"] == b_id]

    if not q_list:
        st.warning("Belum ada soal pada bab ini. Tambahkan melalui **Dashboard Tutor / CMS**.")
    else:
        with st.form("eval_form"):
            user_answers = {}
            for i, q in enumerate(q_list):
                st.markdown(f"**{i+1}. [{q['level']}]** {q['tanya']}")
                user_answers[i] = st.radio(f"Jawaban soal {i+1}:", q["opsi"], key=f"eval_{i}", index=None)
                st.write("")
            submitted = st.form_submit_button("✅ Kumpulkan & Nilai Otomatis", type="primary")
        
        if submitted:
            benar = 0
            for i, q in enumerate(q_list):
                if user_answers[i] == q["jawab"]:
                    benar += 1
            skor = round((benar / len(q_list)) * 100, 1)
            st.balloons() if skor >= 80 else None
            st.markdown(f"### 🎯 Skor Akhir: **{skor} / 100** ({benar} benar dari {len(q_list)} soal)")
            
            xp_gain = benar * 10
            add_xp(xp_gain, f"Evaluasi {pilihan_bab}")
            db["student"]["quiz_history"].append({
                "tanggal": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                "bab": pilihan_bab,
                "skor": skor
            })
            save_db(db)
            st.success(f"Progres disimpan! Kamu mendapatkan **+{xp_gain} XP**.")

            with st.expander("📖 Lihat Pembahasan Lengkap", expanded=True):
                for i, q in enumerate(q_list):
                    is_ok = user_answers[i] == q["jawab"]
                    st.markdown(f"{'✅' if is_ok else '❌'} **Soal {i+1}:** Jawaban kamu: `{user_answers[i]}` | Kunci: **`{q['jawab']}`**\n> {q['bahas']}")

# ==========================================
# 6. DASHBOARD TUTOR
# ==========================================
elif menu == "👨‍🏫 Dashboard Tutor":
    st.markdown("## 👨‍🏫 Dashboard Tutor & Monitoring Siswa")
    col1, col2, col3 = st.columns(3)
    col1.metric("Nama Siswa", db["student"]["name"])
    col2.metric("Total Sesi Kuis", len(db["student"]["quiz_history"]))
    avg_score = round(np.mean([h["skor"] for h in db["student"]["quiz_history"]]), 1) if db["student"]["quiz_history"] else 0
    col3.metric("Rata-rata Nilai", f"{avg_score}")

    st.subheader("📋 Riwayat Evaluasi Siswa")
    if db["student"]["quiz_history"]:
        st.dataframe(pd.DataFrame(db["student"]["quiz_history"]), use_container_width=True, hide_index=True)
    else:
        st.info("Belum ada data pengerjaan kuis.")

    st.subheader("💬 Tambah Catatan Pembelajaran Tutor")
    new_note = st.text_area("Tulis rekomendasi atau evaluasi untuk siswa:")
    if st.button("Simpan Catatan Tutor"):
        if new_note.strip():
            db["student"]["tutor_notes"].append(new_note.strip())
            save_db(db)
            st.success("Catatan tutor berhasil ditambahkan!")
            st.rerun()

# ==========================================
# 7. SUMBER & BACKUP (CMS FLEKSIBEL)
# ==========================================
elif menu == "📂 Sumber & Backup (CMS)":
    st.markdown("## 📂 Manajemen Sumber Belajar & Bank Soal (CMS)")
    st.caption("Tambahkan buku referensi, bab baru, atau soal orisinal tanpa perlu mengubah kode program.")
    cms_t1, cms_t2, cms_t3, cms_t4 = st.tabs(["📖 Daftar Sumber", "➕ Tambah Sumber Baru", "➕ Tambah Soal Baru", "💾 Backup & Restore"])

    with cms_t1:
        st.dataframe(pd.DataFrame(db["sources"]), use_container_width=True, hide_index=True)

    with cms_t2:
        with st.form("add_source"):
            s_title = st.text_input("Judul Buku / Modul")
            s_author = st.text_input("Penulis")
            s_pub = st.text_input("Penerbit")
            s_year = st.number_input("Tahun Terbit", 1990, 2030, 2025)
            s_type = st.selectbox("Jenis Sumber", ["Buku Teks Utama", "Modul Pengayaan", "LKS / Bank Soal", "Referensi Kurikulum"])
            if st.form_submit_button("Simpan Sumber Referensi"):
                if s_title:
                    new_id = f"src_{int(datetime.datetime.now().timestamp())}"
                    db["sources"].append({"id": new_id, "title": s_title, "author": s_author, "publisher": s_pub, "year": int(s_year), "isbn": "-", "type": s_type})
                    save_db(db)
                    st.success(f"Sumber **{s_title}** berhasil ditambahkan!")
                    st.rerun()

    with cms_t3:
        with st.form("add_question"):
            bab_opts = {c["judul"]: c["id"] for c in db["chapters"]}
            q_bab = st.selectbox("Pilih Bab", list(bab_opts.keys()))
            q_lvl = st.selectbox("Tingkat Kesulitan", ["Level 1", "Level 2", "Level 3", "Level 4", "Level 5"])
            q_text = st.text_area("Pertanyaan")
            o1 = st.text_input("Opsi A")
            o2 = st.text_input("Opsi B")
            o3 = st.text_input("Opsi C")
            o4 = st.text_input("Opsi D")
            o5 = st.text_input("Opsi E")
            q_key = st.selectbox("Kunci Jawaban", ["A", "B", "C", "D", "E"])
            q_exp = st.text_area("Pembahasan Lengkap")
            if st.form_submit_button("Tambahkan ke Bank Soal"):
                opsi = [o1, o2, o3, o4, o5]
                key_map = {"A": o1, "B": o2, "C": o3, "D": o4, "E": o5}
                if q_text and all(opsi):
                    db["questions"].append({"bab": bab_opts[q_bab], "level": q_lvl, "tanya": q_text, "opsi": opsi, "jawab": key_map[q_key], "bahas": q_exp})
                    save_db(db)
                    st.success("Soal baru berhasil disimpan!")
                    st.rerun()
                else:
                    st.error("Mohon lengkapi pertanyaan dan seluruh opsi A–E.")

    with cms_t4:
        st.subheader("Ekspor / Cadangkan Data (JSON)")
        json_str = json.dumps(db, ensure_ascii=False, indent=2)
        st.download_button("⬇️ Unduh Backup sipa_study_data.json", data=json_str, file_name="sipa_study_data.json", mime="application/json")
        
        st.subheader("Pulihkan Data dari Backup")
        uploaded = st.file_uploader("Unggah file backup (.json)", type=["json"])
        if uploaded is not None:
            try:
                restored = json.load(uploaded)
                if st.button("Pulihkan Data Sekarang"):
                    st.session_state.db = restored
                    save_db(restored)
                    st.success("Data berhasil dipulihkan!")
                    st.rerun()
            except Exception as e:
                st.error(f"Gagal membaca file: {e}")
