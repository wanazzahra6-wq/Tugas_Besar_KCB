import streamlit as st
import pandas as pd
import joblib
import time
import os
from sklearn.tree import DecisionTreeClassifier

# Konfigurasi halaman
st.set_page_config(
    page_title="Prediksi Keuangan Akhir Bulan Mahasiswa Kos",
    layout="centered"
)

st.title("Sistem Peringatan Dini Keuangan Mahasiswa Kos")
st.write(
    "Aplikasi ini memprediksi kondisi keuangan akhir bulan (**Aman**, **Waspada**, atau **Defisit**) "
    "berdasarkan pola pengeluaran dan kebiasaan bulanan menggunakan algoritma **Decision Tree**."
)

URUTAN_KOLOM_MODEL = [
    "sewa", "makan_hari", "biaya_makan", "nongkrong", "jarak", "internet", "laundry",
    "area_Dr. Mansyur / Jamin Ginting", "area_Lainnya", "area_Padang Bulan", "area_Setia Budi / Tanjung Sari",
    "transport_Jalan kaki/Sepeda", "transport_Motor pribadi", "transport_Ojek/Angkot"
]

@st.cache_resource
def load_model():
    # 1. Coba muat file .joblib dari Anggota 2 (Naila)
    for path in ["model_pohon_keputusan.joblib", "model_decision_tree.joblib"]:
        if os.path.exists(path):
            try:
                return joblib.load(path)
            except Exception:
                # Jika gagal karena perbedaan versi scikit-learn, lanjut ke penyesuaian otomatis
                pass

    # 2. Penyesuaian otomatis dari data berlabel.csv menggunakan parameter identik model Naila
    if os.path.exists("data berlabel.csv"):
        df = pd.read_csv("data berlabel.csv")
        fitur = ["area", "sewa", "makan_hari", "biaya_makan", "nongkrong", "jarak", "transport", "internet", "laundry"]
        X = pd.get_dummies(df[fitur]).reindex(columns=URUTAN_KOLOM_MODEL, fill_value=0)
        y = df["label"]

        clf = DecisionTreeClassifier(
            criterion="gini",
            splitter="best",
            max_depth=4,
            min_samples_split=2,
            min_samples_leaf=1,
            random_state=42
        )
        clf.fit(X, y)
        joblib.dump(clf, "model_pohon_keputusan.joblib")
        return clf

    return None

model = load_model()

# Sidebar: Preset Contoh Masukan
st.sidebar.header("Contoh Skenario Uji Cepat")
st.sidebar.caption("Pilih skenario untuk mengisi formulir secara otomatis:")

preset = st.sidebar.radio(
    "Pilih Skenario:",
    [
        "Input Manual",
        "Contoh 1: Kondisi Aman",
        "Contoh 2: Kondisi Waspada",
        "Contoh 3: Kondisi Defisit",
        "Contoh 4: Kasus Batas (False-Safe)"
    ]
)

# Urutan default: (saku, sewa, area, jarak, transport, makan_hari, biaya_makan, nongkrong, internet, laundry, total)
defaults = {
    "Input Manual": (1800000, 750000, "Padang Bulan", 1.5, "Jalan kaki/Sepeda", 2, 15000, 2.0, 150000, 1, 1500000),
    "Contoh 1: Kondisi Aman": (2000000, 850000, "Padang Bulan", 0.8, "Jalan kaki/Sepeda", 1, 15000, 2.0, 100000, 0, 1200000),
    "Contoh 2: Kondisi Waspada": (1500000, 550000, "Padang Bulan", 0.6, "Jalan kaki/Sepeda", 2, 15000, 3.0, 200000, 0, 1450000),
    "Contoh 3: Kondisi Defisit": (1200000, 750000, "Padang Bulan", 1.5, "Jalan kaki/Sepeda", 3, 15000, 4.0, 180000, 2, 1650000),
    "Contoh 4: Kasus Batas (False-Safe)": (1000000, 750000, "Padang Bulan", 1.0, "Ojek/Angkot", 3, 15000, 3.5, 200000, 3, 2000000),
}

(
    def_saku, def_sewa, def_area, def_jarak, def_transport,
    def_makan_hari, def_biaya_makan, def_nongkrong, def_internet,
    def_laundry, def_total
) = defaults[preset]

area_opsi = ["Padang Bulan", "Dr. Mansyur / Jamin Ginting", "Setia Budi / Tanjung Sari", "Lainnya"]
transport_opsi = ["Jalan kaki/Sepeda", "Motor pribadi", "Ojek/Angkot"]

st.divider()
st.subheader("Masukkan Data Keuangan & Kebiasaan Bulanan")
st.caption("Langkah penggunaan: (1) Isi atau pilih skenario di sidebar, lalu (2) klik tombol Prediksi.")

with st.form("form_prediksi"):
    col1, col2 = st.columns(2)

    with col1:
        saku = st.number_input(
            "Total Pemasukan / Uang Saku per Bulan (Rp)",
            min_value=0, value=int(def_saku), step=50000
        )
        sewa = st.number_input(
            "Biaya Sewa Kos per Bulan (Rp)",
            min_value=0, value=int(def_sewa), step=50000
        )
        area = st.selectbox(
            "Lokasi / Area Kos", area_opsi, index=area_opsi.index(def_area)
        )
        jarak = st.number_input(
            "Jarak Kos ke Kampus (km)",
            min_value=0.0, value=float(def_jarak), step=0.1
        )
        transport = st.selectbox(
            "Jenis Transportasi Utama", transport_opsi, index=transport_opsi.index(def_transport)
        )

    with col2:
        makan_hari = st.number_input(
            "Frekuensi Beli Makan di Luar per Hari (kali)",
            min_value=0, max_value=10, value=int(def_makan_hari), step=1
        )
        biaya_makan = st.number_input(
            "Rata-rata Biaya Sekali Makan (Rp)",
            min_value=0, value=int(def_biaya_makan), step=1000
        )
        nongkrong = st.number_input(
            "Frekuensi Jajan / Nongkrong per Minggu (kali)",
            min_value=0.0, max_value=21.0, value=float(def_nongkrong), step=0.5
        )
        internet = st.number_input(
            "Rata-rata Biaya Kuota & Listrik per Bulan (Rp)",
            min_value=0, value=int(def_internet), step=10000
        )
        laundry = st.number_input(
            "Frekuensi Jasa Laundry per Minggu (kali)",
            min_value=0, max_value=7, value=int(def_laundry), step=1
        )

    total = st.number_input(
        "Rata-rata Total Pengeluaran Bulanan (Rp)",
        min_value=0, value=int(def_total), step=50000,
        help="Digunakan sebagai indikator pembanding rasio keuangan akhir bulan."
    )

    submitted = st.form_submit_button("Prediksi Kondisi Keuangan", use_container_width=True)

if submitted:
    start_time = time.perf_counter()

    raw_df = pd.DataFrame([{
        "area": area,
        "sewa": float(sewa),
        "makan_hari": float(makan_hari),
        "biaya_makan": float(biaya_makan),
        "nongkrong": float(nongkrong),
        "jarak": float(jarak),
        "transport": transport,
        "internet": float(internet),
        "laundry": float(laundry)
    }])

    st.divider()
    st.subheader("Hasil Prediksi & Interpretasi")

    if model is not None:
        encoded_df = pd.get_dummies(raw_df)
        kolom_target = list(model.feature_names_in_) if hasattr(model, "feature_names_in_") else URUTAN_KOLOM_MODEL
        input_model = encoded_df.reindex(columns=kolom_target, fill_value=0)

        prediksi = str(model.predict(input_model)[0]).strip().lower()
        elapsed_ms = (time.perf_counter() - start_time) * 1000

        if prediksi == "aman":
            st.success("**Kategori Kondisi Keuangan: AMAN**")
            st.write("Pola pengeluaran harian dan rutin diprediksi masih terkendali hingga akhir bulan.")
        elif prediksi == "waspada":
            st.warning("**Kategori Kondisi Keuangan: WASPADA**")
            st.write("Pola pengeluaran mulai mendekati batas aman. Disarankan mengerem konsumsi harian atau biaya non-pokok.")
        else:
            st.error("**Kategori Kondisi Keuangan: DEFISIT**")
            st.write("Pola pengeluaran harian dan biaya rutin berisiko tinggi menyebabkan defisit di akhir bulan.")
    else:
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        st.error(
            "File model_pohon_keputusan.joblib maupun data berlabel.csv tidak ditemukan di folder proyek."
        )

    # Ringkasan indikator keuangan & efisiensi
    estimasi_sisa = saku - total
    rasio_sisa = ((saku - total) / saku * 100) if saku > 0 else 0.0
    estimasi_makan_bulanan = makan_hari * biaya_makan * 30

    c1, c2, c3 = st.columns(3)
    c1.metric("Estimasi Sisa Akhir Bulan", f"Rp {estimasi_sisa:,.0f}")
    c2.metric("Rasio Sisa Uang Saku", f"{rasio_sisa:.1f}%")
    c3.metric("Waktu Proses Sistem", f"{elapsed_ms:.2f} ms")

    pos_pengeluaran = {
        "Sewa Kos": sewa,
        "Estimasi Makan Luar (30 hari)": estimasi_makan_bulanan,
        "Kuota & Listrik": internet,
    }
    pos_terbesar = max(pos_pengeluaran, key=pos_pengeluaran.get)
    st.caption(
        f"**Catatan Pengeluaran:** Komponen teridentifikasi terbesar berasal dari **{pos_terbesar}** "
        f"(±Rp {pos_pengeluaran[pos_terbesar]:,.0f}/bulan)."
    )