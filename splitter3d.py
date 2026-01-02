import os
import trimesh
import numpy as np

def split_stl(input_path, cols, rows, output_folder):
    # 1. Load Model STL
    print(f"Sedang memuat {input_path} ... (ini mungkin memakan waktu)")
    try:
        mesh = trimesh.load(input_path)
    except Exception as e:
        print(f"Gagal memuat file: {e}")
        return

    # Pastikan output folder ada
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 2. Dapatkan bounding box (batas dimensi)
    # bounds[0] adalah titik min (x,y,z), bounds[1] adalah titik max
    min_x, min_y, _ = mesh.bounds[0]
    max_x, max_y, _ = mesh.bounds[1]
    
    total_width = max_x - min_x
    total_height = max_y - min_y
    
    step_x = total_width / cols
    step_y = total_height / rows

    print(f"Dimensi Model: {total_width:.2f} x {total_height:.2f} unit")
    print(f"Grid: {cols} Kolom x {rows} Baris")
    print(f"Ukuran per tile: ~{step_x:.2f} x ~{step_y:.2f} unit")

    count = 0

    # 3. Proses Pemotongan
    # Strategi: Kita potong dulu sumbu X (Kolom), lalu hasilnya dipotong sumbu Y (Baris)
    
    # Loop Kolom (Sumbu X)
    for x in range(cols):
        # Tentukan batas X untuk kolom ini
        x_start = min_x + (x * step_x)
        x_end = min_x + ((x + 1) * step_x)
        
        # --- CUTTING X (Membuat Jalur Vertikal) ---
        # Kita copy mesh asli agar tidak rusak
        col_mesh = mesh.copy()
        
        # Potong sisi kiri (Buang segala sesuatu di kiri x_start)
        # Normal [1,0,0] artinya kita ambil sisi KANAN dari bidang potong
        if x > 0: 
            col_mesh = trimesh.intersections.slice_mesh_plane(
                mesh=col_mesh, 
                plane_normal=[1, 0, 0], 
                plane_origin=[x_start, 0, 0], 
                cap=True
            )

        # Potong sisi kanan (Buang segala sesuatu di kanan x_end)
        # Normal [-1,0,0] artinya kita ambil sisi KIRI dari bidang potong
        if x < cols - 1:
            col_mesh = trimesh.intersections.slice_mesh_plane(
                mesh=col_mesh, 
                plane_normal=[-1, 0, 0], 
                plane_origin=[x_end, 0, 0], 
                cap=True
            )

        # Jika hasil potongan kosong (mungkin area kosong di model), skip
        if col_mesh.is_empty:
            continue

        # Loop Baris (Sumbu Y) pada Jalur Vertikal yang sudah jadi
        for y in range(rows):
            # Tentukan batas Y untuk baris ini
            y_start = min_y + (y * step_y)
            y_end = min_y + ((y + 1) * step_y)
            
            # Copy mesh kolom untuk dipotong jadi tile
            tile_mesh = col_mesh.copy()

            # Potong sisi bawah (Keep sisi ATAS/Upper dari y_start)
            # Normal [0,1,0]
            if y > 0:
                tile_mesh = trimesh.intersections.slice_mesh_plane(
                    mesh=tile_mesh, 
                    plane_normal=[0, 1, 0], 
                    plane_origin=[0, y_start, 0], 
                    cap=True
                )

            # Potong sisi atas (Keep sisi BAWAH/Lower dari y_end)
            # Normal [0,-1,0]
            if y < rows - 1:
                tile_mesh = trimesh.intersections.slice_mesh_plane(
                    mesh=tile_mesh, 
                    plane_normal=[0, -1, 0], 
                    plane_origin=[0, y_end, 0], 
                    cap=True
                )

            # Simpan jika mesh tidak kosong
            if not tile_mesh.is_empty:
                # Format nama file: tile_ROW_COL.stl
                # y+1 agar mulai dari 1, x+1 agar mulai dari 1
                # Kita gunakan invert Y logic jika ingin urutan dari atas ke bawah, 
                # tapi standar 3D biasanya Y naik dari bawah ke atas.
                filename = f"tile_row{y+1:02d}_col{x+1:02d}.stl"
                save_path = os.path.join(output_folder, filename)
                
                tile_mesh.export(save_path)
                print(f"Disimpan: {filename}")
                count += 1
            else:
                print(f"Tile baris {y+1} kolom {x+1} kosong (dilewati).")

    print(f"\nSelesai! {count} bagian tersimpan di folder '{output_folder}'.")

# --- KONFIGURASI ---
INPUT_STL = '1P.stl'          # Pastikan file STL ada di folder yang sama
OUTPUT_FOLDER = 'potongan_panel_3d'
COLS = 5  # Sumbu X (Lebar)
ROWS = 6  # Sumbu Y (Panjang/Tinggi)

if __name__ == "__main__":
    split_stl(INPUT_STL, COLS, ROWS, OUTPUT_FOLDER)