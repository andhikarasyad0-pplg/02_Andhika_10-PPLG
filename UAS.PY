# Kapasitas buku
judul = ["Laskar Pelangi", "Bumi Manusia", "Filosofi Teras"]
penulis = ["Andrea Hirata", "Pramoedya", "Henry Manampiring"]
status = ["Tersedia", "Tersedia", "Dipinjam"]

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
