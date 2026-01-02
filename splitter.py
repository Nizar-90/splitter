import os
from PIL import Image

def split_image(image_path, cols, rows, output_folder):
    # 1. Load Gambar
    try:
        img = Image.open(image_path)
    except FileNotFoundError:
        print("File tidak ditemukan!")
        return

    # Buat folder output jika belum ada
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    img_width, img_height = img.size
    
    # 2. Hitung ukuran per potongan (dalam pixel)
    # Kita menggunakan floor division (//) agar bulat, 
    # sisa pixel di pinggir akan diabaikan (biasanya sangat kecil tak terlihat)
    tile_w = img_width // cols
    tile_h = img_height // rows

    print(f"Dimensi Asli: {img_width}x{img_height}")
    print(f"Grid: {cols} Kolom x {rows} Baris")
    print(f"Ukuran per tile: {tile_w}x{tile_h} pixel")

    # 3. Loop pemotongan
    count = 0
    for y in range(rows):
        for x in range(cols):
            # Tentukan koordinat crop (left, upper, right, lower)
            left = x * tile_w
            upper = y * tile_h
            right = left + tile_w
            lower = upper + tile_h
            
            # Lakukan crop
            tile = img.crop((left, upper, right, lower))
            
            # Format nama file: row_col.stl (agar mudah diurutkan nanti)
            # Contoh: tile_01_02.stl (Baris 1, Kolom 2)
            filename = f"tile_{y+1:02d}_{x+1:02d}.stl"
            save_path = os.path.join(output_folder, filename)
            
            tile.save(save_path)
            print(f"Disimpan: {filename}")
            count += 1

    print(f"\nSelesai! {count} gambar tersimpan di folder '{output_folder}'.")

# --- KONFIGURASI ---
# Ganti 'desain_saya.png' dengan nama file gambar Anda
IMAGE_PATH = '1P.stl' 
OUTPUT_FOLDER = 'hasil_potongan_panel-3'
COLS = 6  # Sumbu X (Lebar 75.5 cm dibagi ~12.5 cm)
ROWS = 7  # Sumbu Y (Panjang 91 cm dibagi ~13 cm)

split_image(IMAGE_PATH, COLS, ROWS, OUTPUT_FOLDER)