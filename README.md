# Sistem Peringatan Dini Keuangan Akhir Bulan Mahasiswa Kos

Aplikasi web interaktif berbasis **Streamlit** yang memprediksi kondisi keuangan akhir bulan mahasiswa kos ke dalam kategori **Aman**, **Waspada**, atau **Defisit** menggunakan model **Decision Tree**. Aplikasi ini dikembangkan sebagai luaran Tugas Besar Mata Kuliah Kecerdasan Buatan (ILK3107), Program Studi S1 Ilmu Komputer, Universitas Sumatera Utara.

---

## Struktur Folder Proyek

Pastikan seluruh file berikut berada di dalam satu folder yang sama sebelum menjalankan aplikasi:

```text
Projek KCB/
├── app.py                        # Kode utama antarmuka aplikasi Streamlit
├── model_decision_tree.joblib    # File model Decision Tree terlatih
├── requirements.txt              # Daftar pustaka Python yang diperlukan
└── README.md                     # Dokumentasi petunjuk penggunaan & contoh uji
```

---

## Petunjuk Instalasi dan Menjalankan Aplikasi

1. **Siapkan Lingkungan Python**
   Pastikan **Python 3.9 atau versi lebih baru** sudah terpasang di perangkat.

2. **Buka Terminal pada Folder Proyek**
   Arahkan terminal (Command Prompt / PowerShell / Terminal VS Code) ke dalam direktori tempat file `app.py` disimpan.

3. **Instal Pustaka yang Dibutuhkan**
   Jalankan perintah berikut untuk memasang seluruh dependensi:
   ```bash
   pip install -r requirements.txt
   ```
   *(Catatan: Pada sistem operasi Windows yang menggunakan Python Launcher, gunakan `py -m pip install -r requirements.txt`).*

4. **Jalankan Aplikasi Streamlit**
   Ketik perintah berikut untuk memulai server lokal:
   ```bash
   streamlit run app.py
   ```
   *(Atau gunakan `py -m streamlit run app.py` pada Windows).*

5. **Akses Aplikasi di Browser**
   Aplikasi akan otomatis terbuka di peramban (*browser*) pada alamat lokal **`http://localhost:8501`**.

---

## Cara Penggunaan Aplikasi

1. **Isi Parameter atau Pilih Skenario Cepat:**
   * Pengguna dapat mengisi 11 parameter pemasukan dan pengeluaran bulanan secara manual pada formulir utama, **atau**
   * Membuka panel **Sidebar** di sisi kiri layar untuk memilih **Contoh Skenario Uji Cepat** (*Contoh 1* hingga *Contoh 4*) guna mengisi formulir secara otomatis.
2. **Jalankan Prediksi:**
   * Klik tombol **🔍 Prediksi Kondisi Keuangan**.
3. **Baca Hasil dan Rekomendasi:**
   * Sistem akan menampilkan kategori prediksi (**Aman**, **Waspada**, atau **Defisit**), penjelasan singkat, estimasi selisih dana akhir bulan, rasio pengeluaran terhadap pemasukan, komponen pengeluaran terbesar, serta waktu proses inferensi sistem.

---

## Contoh Masukan dan Keluaran Pengujian

Tabel berikut dapat digunakan sebagai acuan pengujian aplikasi

| Skenario Uji | Ringkasan Data Masukan | Keluaran Kategori | Interpretasi Hasil Sistem |
| :--- | :--- | :--- | :--- |
| **Kasus 1 (Normal — Aman)** | Pemasukan: `Rp2.000.000`<br>Sewa kos: `Rp550.000` (Padang Bulan)<br>Makan luar: `2x/hari` (`@Rp13.000`)<br>Nongkrong: `1x/minggu`<br>Transportasi: `Jalan Kaki` (`1,0 km`)<br>Kuota & listrik: `Rp80.000` \| Laundry: `1x/minggu`<br>Total pengeluaran: `Rp1.350.000` | **AMAN** | Rasio pengeluaran sebesar **67,5%** dari pemasukan. Estimasi sisa dana akhir bulan sekitar **Rp650.000**, sehingga masih tersedia cadangan dana yang memadai. |
| **Kasus 2 (Normal — Waspada)** | Pemasukan: `Rp1.500.000`<br>Sewa kos: `Rp650.000` (Dr. Mansyur)<br>Makan luar: `2x/hari` (`@Rp15.000`)<br>Nongkrong: `3x/minggu`<br>Transportasi: `Sepeda / Motor Pribadi` (`2,0 km`)<br>Kuota & listrik: `Rp100.000` \| Laundry: `2x/minggu`<br>Total pengeluaran: `Rp1.380.000` | **WASPADA** | Rasio pengeluaran mencapai **92,0%** dari pemasukan. Sisa dana akhir bulan sangat tipis (**±Rp120.000**) sehingga pengguna perlu mengerem pengeluaran fleksibel. |
| **Kasus 3 (Normal — Defisit)** | Pemasukan: `Rp1.300.000`<br>Sewa kos: `Rp750.000` (Setia Budi / Tanjung Sari)<br>Makan luar: `3x/hari` (`@Rp18.000`)<br>Nongkrong: `4x/minggu`<br>Transportasi: `Ojek Online` (`3,5 km`)<br>Kuota & listrik: `Rp150.000` \| Laundry: `2x/minggu`<br>Total pengeluaran: `Rp1.650.000` | **DEFISIT** | Rasio pengeluaran melampaui pemasukan (**126,9%**) dengan estimasi selisih **-Rp350.000**, menandakan risiko tinggi kehabisan dana sebelum akhir bulan. |
| **Kasus 4 (Kasus Batas / *Edge Case*)** | Pemasukan: `Rp2.500.000`<br>Sewa kos: `Rp500.000` (Padang Bulan)<br>Makan luar: `1x/hari` (`@Rp12.000`)<br>Nongkrong: `1x/minggu`<br>Transportasi: `Jalan Kaki` (`1,0 km`)<br>Kuota & listrik: `Rp70.000` \| Laundry: `1x/minggu`<br>Total pengeluaran: `Rp2.350.000` | **Bergantung Bobot Pohon** | Menguji kondisi ketika pengeluaran rutin harian terlihat rendah dan uang saku besar, tetapi terdapat pengeluaran insidental besar sehingga rasio pengeluaran mencapai **94,0%** (sisa hanya **Rp150.000**). |

---

## Anggota Kelompok

* **Mella Vonia (251401005)** — *Preprocessing*, eksplorasi data (EDA), dan pelabelan dataset.
* **Naila Azzahra (251401026)** — Evaluasi *5-fold stratified cross-validation*, perbandingan *baseline*, dan analisis metrik.
* **Rizqa Faiza Raihanah (251401074)** — Pemodelan klasifikasi *Decision Tree* dan ekspor model terlatih.
* **Wan Azzahra Putri Zalfi (251401092)** — Pengembangan antarmuka aplikasi *Streamlit*, penyusunan dependensi, dan dokumentasi teknis.
