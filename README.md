## Perpustakaan mini

## Identitas
* **Nama Lengkap :** Andhika Rasyad Oktaviano
* **Kelas :** 10_PPLG
* **Absen :** 02

## Deskripsi Aplikasi
Aplikasi Perpustakaan Mini adalah program berbasis terminal sederhana untuk mencatat data buku dan transaksi peminjaman di perpustakaan. Data buku disimpan menggunakan array (maksimal 15 buku) yang memuat judul, penulis, dan status buku (Tersedia atau Dipinjam).

## Fitur dan keterangan
* **Tambah Data Buku :** Input judul dan penulis buku baru; status otomatis diatur menjadi Tersedia.
* **Tampilkan Data Buku :** Melihat semua data buku yang tersimpan dalam array beserta statusnya.
* **Ubah Data Buku :** Mengubah judul atau penulis berdasarkan nomor/judul buku tanpa mengubah status.
* **Hapus Data Buku :** Menghapus data buku dari array (ditolak jika buku sedang Dipinjam).
* **Peminjaman Buku :** Mengubah status buku dari Tersedia menjadi Dipinjam.
* **Pengembalian Buku :** Mengubah status buku dari Dipinjam kembali menjadi Tersedia.

## Mockup
### Menu Utama
![](Screenshot-2026-12-02-112232.png)
### Tambah data buku
![](Screenshot-2026-12-02-112258.png)
### Ubah data buku
![](Screenshot-2026-12-02-112315.png)
### Hapus data buku
![](Screenshot-2026-12-02-112332.png)
### Peminjaman buku
![](Screenshot-2026-12-02-112603.png)
### Pengembaliaan buku
![](Screenshot-2026-12-02-112618.png)

## USE CASE DIAGRAM
![](use-case.png)


jumlah = 3

# Menampilkan buku
def tampilkan_buku():
    print("\n=== DAFTAR BUKU ===")
    # Percabangan if else atau switch
    if jumlah == 0:
        print("Belum ada buku.")
    else:
        # perulangan for, while, atau do-while
        for i in range(jumlah):
            #range Menentukan jumlah pengulangan
            print(i + 1, judul[i], "|", penulis[i], "|", status[i])
            # array untuk menyimpan data [...]


# Menambah buku
def tambah_buku():
    #global	Menggunakan variabel dari luar fungsi
    global jumlah

  if jumlah < 15:
        j = input("Judul buku: ")
        p = input("Nama penulis: ")
        if j != "" and p != "":
            #append	Menambahkan data
            judul.append(j)
            penulis.append(p)
            status.append("Tersedia")
            jumlah = jumlah + 1
            print("Buku berhasil ditambahkan!")
        else:
            print("Data tidak boleh kosong!")
    else:
        print("Buku sudah penuh!")


# Mengubah buku
def ubah_buku():
    tampilkan_buku()
    
  nomor = int(input("Nomor buku: "))
   if nomor >= 1 and nomor <= jumlah:
        judul[nomor - 1] = input("Judul baru: ")
        penulis[nomor - 1] = input("Penulis baru: ")
        print("Buku berhasil diubah!")
    else:
        print("Buku tidak ditemukan!")


# Menghapus buku
def hapus_buku():
    global jumlah

   tampilkan_buku()
    nomor = int(input("Nomor buku: "))
    if nomor >= 1 and nomor <= jumlah:
        i = nomor - 1
        if status[i] == "Tersedia":
            for j in range(i, jumlah - 1):
                judul[j] = judul[j + 1]
                penulis[j] = penulis[j + 1]
                status[j] = status[j + 1]
            #pop Menghapus data terakhir
            judul.pop()
            penulis.pop()
            status.pop()
            jumlah = jumlah - 1
            print("Buku berhasil dihapus!")
        else:
            print("Buku sedang dipinjam!")
    else:
        print("Buku tidak ditemukan!")


# Meminjam buku
def pinjam_buku():
    tampilkan_buku()
    nomor = int(input("Nomor buku: "))

   if nomor >= 1 and nomor <= jumlah:
      i = nomor - 1
        if status[i] == "Tersedia":
            status[i] = "Dipinjam"
            print("Buku berhasil dipinjam!")
        else:
            print("Buku sedang dipinjam!")
    else:
        print("Buku tidak ditemukan!")


# Mengembalikan buku
def kembali_buku():
    tampilkan_buku()
    nomor = int(input("Nomor buku: "))

   if nomor >= 1 and nomor <= jumlah:
      i = nomor - 1
        if status[i] == "Dipinjam":
            status[i] = "Tersedia"
            print("Buku berhasil dikembalikan!")
        else:
            print("Buku belum dipinjam!")
    else:
        print("Buku tidak ditemukan!")


# Menu utama
pilihan = ""
# perulangan for, while, atau do-while
while pilihan != "0":
    print("\n=== PERPUSTAKAAN MINI ===")
    print("1. Tambah Buku")
    print("2. Tampilkan Buku")
    print("3. Ubah Buku")
    print("4. Hapus Buku")
    print("5. Pinjam Buku")
    print("6. Kembalikan Buku")
    print("0. Keluar")

  pilihan = input("Menu perpustakaan: ")
    if pilihan == "1":
        tambah_buku()
    elif pilihan == "2":
        tampilkan_buku()
    elif pilihan == "3":
        ubah_buku()
    elif pilihan == "4":
        hapus_buku()
    elif pilihan == "5":
        pinjam_buku()
    elif pilihan == "6":
        kembali_buku()
    elif pilihan == "0":
        print("Terima kasih!")
    else:
  print("Pilihan tidak tersedia!")
