# Mesin ATM Sederhana - CLI
akun = {
    "PIN": "1234",
    "Saldo": 500000,
    "Riwayat": []
}

BATAS_TARIK = 1000000

# INPUT ANGKA AMAN
def input_angka(pesan):
    while True:
        data = input(pesan)
        if data.isdigit():
            return int(data)
        else:
            print("Input harus berupa angka.")

# MENU
def menu():
    print("\n=== MENU ATM ===")
    print("1. Cek Saldo")
    print("2. Tarik Tunai")
    print("3. Setor Tunai")
    print("4. Ganti PIN")
    print("5. Lihat Riwayat Transaksi")
    print("6. Hapus Riwayat Transaksi")
    print("7. Transfer Saldo")
    print("8. Ringkasan Transaksi")
    print("9. Keluar")

# CEK SALDO
def cek_saldo():
    print(f"Saldo Anda: Rp {akun['Saldo']}")

# TARIK TUNAI
def tarik_tunai():
    jumlah = input_angka("Masukkan jumlah penarikan: ")

    if jumlah == 0:
        print("Jumlah tidak boleh nol.")
    elif jumlah > BATAS_TARIK:
        print(f"Maksimal tarik per transaksi Rp {BATAS_TARIK}")
    elif jumlah > akun["Saldo"]:
        print("Saldo tidak cukup.")
    else:
        akun["Saldo"] -= jumlah
        akun["Riwayat"].append(f"Tarik tunai Rp {jumlah}")
        print("Penarikan berhasil.")

# SETOR TUNAI
def setor_tunai():
    jumlah = input_angka("Masukkan jumlah setoran: ")

    if jumlah == 0:
        print("Jumlah tidak boleh nol.")
    else:
        akun["Saldo"] += jumlah
        akun["Riwayat"].append(f"Setor tunai Rp {jumlah}")
        print("Setoran berhasil.")

# GANTI PIN
def ganti_pin():
    pin_lama = input("Masukkan PIN lama: ")

    if pin_lama != akun["PIN"]:
        print("PIN lama salah.")
        return

    while True:
        pin_baru = input("Masukkan PIN baru (4 angka): ")
        if pin_baru.isdigit() and len(pin_baru) == 4:
            akun["PIN"] = pin_baru
            akun["Riwayat"].append("Ganti PIN")
            print("PIN berhasil diganti.")
            break
        else:
            print("PIN harus 4 digit angka.")

# LIHAT RIWAYAT
def lihat_riwayat():
    if not akun["Riwayat"]:
        print("Belum ada transaksi.")
    else:
        print("\nRiwayat Transaksi:")
        for i, r in enumerate(akun["Riwayat"], start=1):
            print(f"{i}. {r}")

# HAPUS RIWAYAT
def hapus_riwayat():
    if not akun["Riwayat"]:
        print("Riwayat sudah kosong.")
        return

    konfirmasi = input("Yakin ingin menghapus semua riwayat? (y/t): ").lower()
    if konfirmasi == "y":
        akun["Riwayat"].clear()
        print("Riwayat berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")

# TRANSFER SALDO
def transfer_saldo():
    tujuan = input("Masukkan nomor rekening tujuan: ")

    if not tujuan.isdigit():
        print("Nomor rekening tidak valid.")
        return

    jumlah = input_angka("Masukkan jumlah transfer: ")

    if jumlah == 0:
        print("Jumlah tidak boleh nol.")
    elif jumlah > akun["Saldo"]:
        print("Saldo tidak cukup.")
    else:
        akun["Saldo"] -= jumlah
        akun["Riwayat"].append(f"Transfer Rp {jumlah} ke rekening {tujuan}")
        print("Transfer berhasil.")

# RINGKASAN TRANSAKSI (FITUR TERAKHIR)
def ringkasan_transaksi():
    setor = 0
    tarik = 0
    transfer = 0

    for r in akun["Riwayat"]:
        if "Setor" in r:
            setor += 1
        elif "Tarik" in r:
            tarik += 1
        elif "Transfer" in r:
            transfer += 1

    print("\n=== RINGKASAN TRANSAKSI ===")
    print(f"Saldo saat ini      : Rp {akun['Saldo']}")
    print(f"Total transaksi     : {len(akun['Riwayat'])}")
    print(f"Setor tunai         : {setor}")
    print(f"Tarik tunai         : {tarik}")
    print(f"Transfer            : {transfer}")

# LOGIN PIN
kesempatan = 3
while kesempatan > 0:
    pin = input("Masukkan PIN ATM: ")
    if pin == akun["PIN"]:
        print("Login berhasil.")
        break
    else:
        kesempatan -= 1
        print(f"PIN salah. Sisa percobaan: {kesempatan}")
else:
    print("Akun diblokir.")
    while True:
        pass

# PROGRAM UTAMA
while True:
    menu()
    pilihan = input_angka("Pilih menu (1-9): ")

    if pilihan == 1:
        cek_saldo()
    elif pilihan == 2:
        tarik_tunai()
    elif pilihan == 3:
        setor_tunai()
    elif pilihan == 4:
        ganti_pin()
    elif pilihan == 5:
        lihat_riwayat()
    elif pilihan == 6:
        hapus_riwayat()
    elif pilihan == 7:
        transfer_saldo()
    elif pilihan == 8:
        ringkasan_transaksi()
    elif pilihan == 9:
        print("Terima kasih telah menggunakan ATM.")
        break
    else:
        print("Menu tidak tersedia.")
