import json
import os

USERS = {
    "arif": {"password": "123", "role": "admin"},
    "haekal": {"password": "456", "role": "admin"},
    "alfin": {"password": "789", "role": "admin"},
    "hafiz": {"password": "999", "role": "admin"},
}

# Nama file penyimpanan database JSON
FILE_DATABASE = "database_service.json"
FILE_STOK = "database_stok.json"

# Basis data program
data_service = {}
data_stok = {}


# =====================================================================
# FUNGSI AUTO-SAVE & AUTO-LOAD (SISTEM KEAMANAN DATA)
# =====================================================================
def muat_data_otomatis():
    global data_service, data_stok
    
    # 1. Muat Data Service
    if os.path.exists(FILE_DATABASE):
        try:
            with open(FILE_DATABASE, "r") as file:
                data_service = json.load(file)
        except json.JSONDecodeError:
            data_service = {}
    else:
        data_service = {}
        
    # 2. Muat Data Stok Barang (Jika belum ada, buat default stok awal)
    if os.path.exists(FILE_STOK):
        try:
            with open(FILE_STOK, "r") as file:
                data_stok = json.load(file)
        except json.JSONDecodeError:
            data_stok = {"LCD": 10, "BATERAI": 15, "FLEXIBLE": 20}
    else:
        # Default Master Stok awal jika file baru dibuat
        data_stok = {"LCD": 10, "BATERAI": 15, "FLEXIBLE": 20}
        simpan_stok_otomatis()

def simpan_data_otomatis():
    try:
        with open(FILE_DATABASE, "w") as file:
            json.dump(data_service, file, indent=4)
        print(">> [*] SYSTEM: Data service berhasil disimpan otomatis.")
    except Exception as e:
        print(f">> [!] SYSTEM ERROR: Gagal menyimpan data service ({e})")

def simpan_stok_otomatis():
    try:
        with open(FILE_STOK, "w") as file:
            json.dump(data_stok, file, indent=4)
        print(">> [*] SYSTEM: Data inventori stok berhasil diperbarui otomatis.")
    except Exception as e:
        print(f">> [!] SYSTEM ERROR: Gagal memperbarui file stok ({e})")


# =====================================================================
# 1. FITUR LOGIN & OTENTIKASI
# =====================================================================
def login():
    print("\n" + ">>   SISTEM MANAJEMEN & KEAMANAN UNIT SERVICE   ")
    print(">> ===============================================")
    
    while True:
        username = input(">> Username : ").strip().lower()
        password = input(">> Password : ").strip()

        if username in USERS and USERS[username]["password"] == password:
            role = USERS[username]["role"]
            print("\n>> [+] LOGIN BERHASIL!")
            print(f">>     Selamat datang, {username.capitalize()} | Akses: [{role.upper()}]")
            print(">> ===============================================")
            return role
        else:
            print("\n>> [-] Username atau password salah!")
            print(">>     Silakan coba lagi.\n" + ">> " + "-"*43)


# =====================================================================
# 2. MENU 1: TAMBAH UNIT BARU (CREATE) - INFO STOK DIHAPUS
# =====================================================================
def tambah_unit():
    print("\n>> ================= TAMBAH UNIT BARU =================")
    no_nota = input(">> Masukkan No. Nota (cth: N-101)    : ").strip().upper()
    
    if no_nota in data_service:
        print("\n>> [-] GAGAL: No. Nota tersebut sudah terdaftar dalam antrean!")
        print(">> =====================================================")
        return
        
    nama = input(">> Masukkan Nama Pelanggan           : ").strip()
    no_telp = input(">> Masukkan No. Telepon              : ").strip()
    unit = input(">> Masukkan Nama/Jenis Unit          : ").strip()
    kerusakan = input(">> Masukkan Jenis Kerusakan          : ").strip()
    solusi = input(">> Masukkan Solusi Pengerjaan        : ").strip()
    
    # INFO STOK DI MENU INI SUDAH DIHAPUS SESUAI PERMINTAAN
    
    sparepart = input(">> Masukkan Barang yg Diganti: ").strip()
    pj = input(">> Masukkan Penanggung Jawab (PJ)    : ").strip()
    tgl_masuk = input(">> Masukkan Tanggal Masuk (DD/MM/YY) : ").strip()
    
    # Validasi input wajib isi (Kecuali kolom sparepart yang boleh dikosongkan jika tidak ganti alat)
    if not nama or not unit or not no_telp or not kerusakan or not tgl_masuk or not solusi or not pj:
        print("\n>> [-] GAGAL: Semua kolom data input (kecuali barang ganti) wajib diisi!")
        print(">> =====================================================")
        return
        
    # LOGIKA PENGURANGAN STOK OTOMATIS
    barang_kunci = sparepart.upper()
    if sparepart != "":
        if barang_kunci in data_stok:
            if data_stok[barang_kunci] > 0:
                data_stok[barang_kunci] -= 1  # Kurangi stok otomatis sebanyak 1
                print(f"\n>> [*] INFO: Stok sparepart '{barang_kunci}' otomatis berkurang. (Sisa Stok: {data_stok[barang_kunci]})")
                simpan_stok_otomatis()
            else:
                print(f"\n>> [-] GAGAL: Stok sparepart '{barang_kunci}' saat ini sedang HABIS (0)!")
                print(">>     Pendaftaran unit dibatalkan. Silakan restock barang terlebih dahulu.")
                print(">> =====================================================")
                return
        else:
            print(f"\n>> [!] PERINGATAN: Barang '{sparepart}' tidak tercatat di Master Data Stok.")
            print(">>     Sistem akan tetap menyimpan data service tanpa memotong inventori.")
    else:
        sparepart = "-"  # Jika tidak ada komponen yang diganti, diisi tanda strip
        
    status = "Antre/Pending"
    
    data_service[no_nota] = {
        "nama_pelanggan": nama,
        "no_telepon": no_telp,
        "unit": unit,
        "kerusakan": kerusakan,
        "solusi": solusi,
        "sparepart": sparepart,
        "pj": pj,
        "tgl_masuk": tgl_masuk,
        "status": status
    }
    print("\n>> [+] BERHASIL: Unit service baru telah ditambahkan ke antrean!")
    simpan_data_otomatis()
    print(">> =====================================================")


# =====================================================================
# 3. MENU 2: TAMPILKAN SEMUA ANTREAN (READ) - DESAIN PAS & MINIMALIS
# =====================================================================
def tampilkan_antrean():
    print("\n>> ============================================= DAFTAR ANTREAN SERVICE =============================================")
    if not data_service:
        print(">> [!] Antrean masih kosong.")
        print(">>     Silakan isi data melalui menu Tambah Unit Baru.")
        print(">> ==================================================================================================================")
        return

    # Penyesuaian ukuran lebar kolom agar pas dengan data baru
    w_nota, w_pel, w_unit, w_rusak, w_sol, w_pj, w_tgl, w_stat = 6, 14, 11, 14, 14, 9, 11, 17

    def fmt(text, width):
        text = str(text)
        if len(text) > width:
            return text[:width-3] + "..."
        return text

    garis_horizontal = "=" * (w_nota + w_pel + w_unit + w_rusak + w_sol + w_pj + w_tgl + w_stat + 42)

    print(">> " + garis_horizontal)
    print(f">>  {'NOTA':<{w_nota}}  │  {'PELANGGAN':<{w_pel}}  │  {'UNIT':<{w_unit}}  │  {'KERUSAKAN':<{w_rusak}}  │  {'SOLUSI':<{w_sol}}  │  {'PJ':<{w_pj}}  │  {'TGL MASUK':<{w_tgl}}  │  {'STATUS':<{w_stat}}")
    print(">> " + garis_horizontal)
    
    for nota, detail in data_service.items():
        print(f">>  {fmt(nota, w_nota):<{w_nota}}  │  "
            f"{fmt(detail['nama_pelanggan'], w_pel):<{w_pel}}  │  "
            f"{fmt(detail['unit'], w_unit):<{w_unit}}  │  "
            f"{fmt(detail['kerusakan'], w_rusak):<{w_rusak}}  │  "
            f"{fmt(detail['solusi'], w_sol):<{w_sol}}  │  "
            f"{fmt(detail['pj'], w_pj):<{w_pj}}  │  "
            f"{fmt(detail['tgl_masuk'], w_tgl):<{w_tgl}}  │  "
            f"{fmt(detail['status'], w_stat):<{w_stat}}     ")
            
    print(">> " + garis_horizontal)


# =====================================================================
# 4. MENU 3: CARI UNIT BERDASARKAN NOTA (LINEAR SEARCH) - AKSES ALL
# =====================================================================
def cari_unit():
    print("\n>> ==================== CARI UNIT SERVICE ====================")
    if not data_service:
        print(">> [!] Tidak dapat melakukan pencarian karena antrean masih kosong.")
        print(">> ===========================================================")
        return
        
    target_nota = input(">> Masukkan No. Nota yang dicari: ").strip().upper()
    
    ditemukan = False
    for nota in data_service.keys():
        if nota == target_nota:
            ditemukan = True
            break
            
    if ditemukan:
        detail = data_service[target_nota]
        print("\n>> [+] DATA DITEMUKAN:")
        print(f">>     - No. Nota       : {target_nota}")
        print(f">>     - Nama Pelanggan : {detail['nama_pelanggan']}")
        print(f">>     - No. Telepon    : {detail['no_telepon']}")
        print(f">>     - Unit Service   : {detail['unit']}")
        print(f">>     - Jenis Kerusakan: {detail['kerusakan']}")
        print(f">>     - Solusi Kerja   : {detail['solusi']}")
        print(f">>     - Barang Diganti : {detail['sparepart']}")
        print(f">>     - Penanggung Jwb : {detail['pj']}")
        print(f">>     - Tanggal Masuk  : {detail['tgl_masuk']}")
        print(f">>     - Status Unit    : {detail['status']}")
    else:
        print(f"\n>> [-] DATA TIDAK DITEMUKAN: No. Nota '{target_nota}' tidak ada di sistem.")
    print(">> ===========================================================")


# =====================================================================
# 5. MENU 4: UPDATE STATUS (UPDATE) - KHUSUS ADMIN
# =====================================================================
def update_status():
    print("\n>> =================== UPDATE STATUS ===================")
    if not data_service:
        print(">> [!] Tidak ada data yang bisa diubah (Antrean Kosong).")
        print(">> =====================================================")
        return
        
    tampilkan_antrean()
    nota = input("\n>> Masukkan No. Nota yang ingin diupdate statusnya: ").strip().upper()
    
    if nota in data_service:
        print("\n>> [*] Petunjuk: Tekan [Enter] langsung jika tidak ingin mengubah status.")
        status_baru = input(f">> Status Baru [{data_service[nota]['status']}] : ").strip()
        
        if status_baru != "":
            data_service[nota]["status"] = status_baru
            print("\n>> [+] BERHASIL: Status unit berhasil diperbarui!")
            simpan_data_otomatis()
        else:
            print("\n>> [*] KETERANGAN: Tidak ada perubahan status dilakukan.")
    else:
        print("\n>> [-] GAGAL: No. Nota tidak ditemukan!")
    print(">> =====================================================")


# =====================================================================
# 6. MENU 5: HAPUS / BATALKAN UNIT SERVIS (DELETE) - KHUSUS ADMIN
# =====================================================================
def hapus_unit():
    print("\n>> ================== HAPUS UNIT SERVICE ==================")
    if not data_service:
        print(">> [!] Tidak ada data yang bisa dihapus (Antrean Kosong).")
        print(">> =====================================================")
        return
        
    tampilkan_antrean()
    nota = input("\n>> Masukkan No. Nota yang ingin dihapus/dibatal: ").strip().upper()
    
    if nota in data_service:
        # Menghapus unit servis menggunakan kata kunci 'del'
        del data_service[nota]
        print(f"\n>> [+] BERHASIL: Unit dengan No. Nota '{nota}' telah dihapus dari antrean!")
        simpan_data_otomatis()
    else:
        print("\n>> [-] GAGAL: No. Nota tidak ditemukan!")
    print(">> =====================================================")


# =====================================================================
# 7. MENU 6: URUTKAN ANTREAN BERDASARKAN NAMA (BUBBLE SORT)
# =====================================================================
def urutkan_antrean():
    print("\n>> ============= URUTKAN ANTREAN BERDASARKAN NAMA (BUBBLE SORT) =============")
    if not data_service:
        print(">> [!] Antrean masih kosong.")
        print(">> ==========================================================================")
        return
    
    # Mengonversi dictionary data_service menjadi list untuk keperluan pengerjaan bubble sort
    daftar_antrean = list(data_service.items())
    n = len(daftar_antrean)
    
    # Algoritma Bubble Sort berdasarkan nama pelanggan (case-insensitive menggunakan .lower())
    for i in range(n):
        for j in range(0, n - i - 1):
            nama_a = daftar_antrean[j][1]["nama_pelanggan"].lower()
            nama_b = daftar_antrean[j + 1][1]["nama_pelanggan"].lower()
            if nama_a > nama_b:
                # Tukar posisi data jika alfabet nama_a lebih besar dari nama_b
                daftar_antrean[j], daftar_antrean[j + 1] = daftar_antrean[j + 1], daftar_antrean[j]
    
    # Cetak data terurut menggunakan format tabel yang sama dengan menu tampilkan_antrean
    w_nota, w_pel, w_unit, w_rusak, w_sol, w_pj, w_tgl, w_stat = 6, 14, 11, 14, 14, 9, 11, 17

    def fmt(text, width):
        text = str(text)
        if len(text) > width:
            return text[:width-3] + "..."
        return text

    garis_horizontal = "=" * (w_nota + w_pel + w_unit + w_rusak + w_sol + w_pj + w_tgl + w_stat + 42)

    print(">> " + garis_horizontal)
    print(f">>  {'NOTA':<{w_nota}}  │  {'PELANGGAN':<{w_pel}}  │  {'UNIT':<{w_unit}}  │  {'KERUSAKAN':<{w_rusak}}  │  {'SOLUSI':<{w_sol}}  │  {'PJ':<{w_pj}}  │  {'TGL MASUK':<{w_tgl}}  │  {'STATUS':<{w_stat}}")
    print(">> " + garis_horizontal)
    
    for nota, detail in daftar_antrean:
        print(f">>  {fmt(nota, w_nota):<{w_nota}}  │  "
            f"{fmt(detail['nama_pelanggan'], w_pel):<{w_pel}}  │  "
            f"{fmt(detail['unit'], w_unit):<{w_unit}}  │  "
            f"{fmt(detail['kerusakan'], w_rusak):<{w_rusak}}  │  "
            f"{fmt(detail['solusi'], w_sol):<{w_sol}}  │  "
            f"{fmt(detail['pj'], w_pj):<{w_pj}}  │  "
            f"{fmt(detail['tgl_masuk'], w_tgl):<{w_tgl}}  │  "
            f"{fmt(detail['status'], w_stat):<{w_stat}}     ")
            
    print(">> " + garis_horizontal)


# =====================================================================
# 8. MENU 7: TAMPILKAN STOK BARANG
# =====================================================================
def tampilkan_stok():
    print("\n>> =================== DAFTAR STOK BARANG ===================")
    if not data_stok:
        print(">> [!] Master data stok kosong.")
        print(">> ==========================================================")
        return
    
    print(">> " + "-"*42)
    print(f">>  {'NAMA BARANG':<20} │  {'JUMLAH STOK':<15}")
    print(">> " + "-"*42)
    for barang, jumlah in data_stok.items():
        print(f">>  {barang:<20} │  {jumlah:<15}")
    print(">> " + "-"*42)


# =====================================================================
# PROGRAM UTAMA
# =====================================================================
def main():
    muat_data_otomatis()
    role = login()
    
    while True:
        print("\n>> ================= MENU UTAMA ===================")
        if role == "admin":
            print(">> 1. Tambah Unit Baru (Create)")
            print(">> 2. Tampilkan Semua Antrean (Read)")
            print(">> 3. Cari Unit Berdasarkan Nota (Linear Search)")
            print(">> 4. Update Status (Update)")
            print(">> 5. Hapus / Batalkan Unit Servis (Delete)")
            print(">> 6. Urutkan Antrean Berdasarkan Nama (Bubble Sort)")
            print(">> 7. Tampilkan Stok Barang")
        else:
            print(">> [-] 1. Tambah Unit Baru (Menu Khusus Admin)")
            print(">> 2. Tampilkan Semua Antrean (Read)")
            print(">> 3. Cari Unit Berdasarkan Nota (Linear Search)")
            print(">> [-] 4. Update Status (Menu Khusus Admin)")
            print(">> [-] 5. Hapus / Batalkan Unit (Menu Khusus Admin)")
            print(">> 6. Urutkan Antrean Berdasarkan Nama (Bubble Sort)")
            print(">> 7. Tampilkan Stok Barang")
            
        print(">> 8. Keluar Sistem")
        print(">> ===============================================")
        
        pilihan = input(">> Pilih Menu (0-8): ").strip()
        
        if pilihan == '1':
            if role == "admin":
                tambah_unit()
            else:
                print("\n>> [!] AKSES DITOLAK: Akun Kasir tidak diizinkan menambah unit baru!")
                print(">> " + "-"*47)
                
        elif pilihan == '2':
            tampilkan_antrean()
            
        elif pilihan == '3':
            cari_unit()
            
        elif pilihan == '4':
            if role == "admin":
                update_status()
            else:
                print("\n>> [!] AKSES DITOLAK: Akun Kasir tidak diizinkan memperbarui data status!")
                print(">> " + "-"*47)

        elif pilihan == '5':
            if role == "admin":
                hapus_unit()
            else:
                print("\n>> [!] AKSES DITOLAK: Akun Kasir tidak diizinkan menghapus unit!")
                print(">> " + "-"*47)

        elif pilihan == '6':
            urutkan_antrean()

        elif pilihan == '7':
            tampilkan_stok()
                
        elif pilihan == '8':
            print("\n>> [+] Terima kasih! Keluar dari sistem...")
            print(">> ===============================================\n")
            break
        else:
            print("\n>> [-] Pilihan tidak valid. Silakan pilih nomor menu yang tersedia.")
            print(">> " + "-"*47)


if __name__ == "__main__":
    main()