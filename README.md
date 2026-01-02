**Project Overview**
- **Purpose:** Dua skrip Python untuk memotong aset besar menjadi bagian lebih kecil.
  - `splitter.py`: Memotong gambar raster (PIL).
  - `splitter3d.py`: Memotong file STL 3D menjadi grid (trimesh).

**Files**
- [splitter.py](splitter.py) — skrip pemotong gambar.
- [splitter3d.py](splitter3d.py) — skrip pemotong model STL 3D.

**Requirements**
- **Python:** 3.8+ rekomendasi.
- **Packages:** lihat `requirements.txt`.

**Installation**
- **Install dependencies:**

```powershell
pip install -r requirements.txt
```

**Usage**
- `splitter.py` (gambar)
  - **Edit:** sesuaikan variabel `IMAGE_PATH`, `COLS`, `ROWS`, `OUTPUT_FOLDER` di awal file.
  - **Jalankan:**

```powershell
python splitter.py
```

- `splitter3d.py` (STL 3D)
  - **Edit:** sesuaikan `INPUT_STL`, `COLS`, `ROWS`, `OUTPUT_FOLDER` di bagian KONFIGURASI.
  - **Jalankan:**

```powershell
python splitter3d.py
```

**Output**
- **Gambar:** hasil disimpan di folder `OUTPUT_FOLDER` sebagai file gambar (nama: `tile_YY_XX.stl` sesuai skrip saat ini).
- **3D STL:** setiap tile disimpan sebagai `.stl` bernama `tile_rowYY_colXX.stl`.

**Notes / Tips**
- Untuk hasil yang presisi, pastikan ukuran dan orientasi input sesuai harapan.
- `splitter.py` menggunakan pembagian integer; sisa piksel di pinggir akan diabaikan.
- `splitter3d.py` memakai `trimesh.intersections.slice_mesh_plane` — proses ini bisa lambat untuk mesh besar.
- Jika terjadi error saat memuat file, periksa path relatif/absolut dan format file.

**Troubleshooting**
- Jika `trimesh` gagal karena ketergantungan tambahan, install paket yang diperlukan oleh platform (contoh: `pyglet`, `shapely`) atau lihat pesan error lengkap.

**Next Steps**
- Saya bisa commit perubahan README/requirements ke branch dan push atas permintaan Anda.

**License**
- Tambahkan lisensi yang Anda kehendaki sebelum publish ke GitHub.
