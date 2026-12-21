
# ==================================================
# PROGRAM KASIR PIXELBYTE
# KASIR DAN PEMECAH KEMBALIAN CERDAS
# Pemrograman Dasar - PI 1A
# ==================================================

# IDENTITAS TOKO DAN PEMBELI
print("=" * 50)
print("       toko azizan elektronik")
print("          KASIR DIGITAL CERDAS")
print("=" * 50)

nama = input("Nama Pembeli       : ")
nim = input("NIM                : ")

# INPUT BARANG PERTAMA
print("\n--- DATA BARANG PERTAMA ---")
h1 = float(input("Harga Keyboard (Rp): "))
q1 = int(input("Jumlah Keyboard    : "))

# INPUT BARANG KEDUA
print("\n--- DATA BARANG KEDUA ---")
h2 = float(input("Harga Mouse (Rp)   : "))
q2 = int(input("Jumlah Mouse       : "))

# INPUT STATUS MEMBER
print("\n--- DATA MEMBER ---")
member = input("Apakah Member? (ya/tidak): ").strip().lower()

# INPUT UANG PEMBAYARAN
print("\n--- PEMBAYARAN ---")
bayar = float(input("Uang Tunai (Rp)    : "))

# PROSES PERHITUNGAN
subtotal = (h1 * q1) + (h2 * q2)

ppn = subtotal * 0.11

total = subtotal + ppn

# LOGIKA VOUCHER MENGGUNAKAN BOOLEAN AND
dapat_voucher = (total >= 100000) and (member == "ya")

# MENGHITUNG KEMBALIAN
kembali = int(bayar - total)

# PEMECAHAN UANG KEMBALIAN
# Menggunakan operator // dan %

pecahan_50rb = kembali // 50000
sisa = kembali % 50000

pecahan_20rb = sisa // 20000
sisa = sisa % 20000

pecahan_10rb = sisa // 10000
sisa = sisa % 10000

pecahan_5rb = sisa // 5000
sisa = sisa % 5000

pecahan_2rb = sisa // 2000
sisa = sisa % 2000

pecahan_1rb = sisa // 1000
sisa = sisa % 1000

# OUTPUT STRUK PEMBAYARAN
print("\n" + "=" * 50)
print("             STRUK PEMBAYARAN")
print("=" * 50)

print(f"Nama Pembeli  : {nama}")
print(f"NIM           : {nim}")
print(f"Status Member : {member}")

print("-" * 50)
print("RINCIAN BARANG")
print("-" * 50)

print(f"Keyboard      : {q1} x Rp{h1:,.0f}")
print(f"Mouse         : {q2} x Rp{h2:,.0f}")

print("-" * 50)
print(f"Subtotal      : Rp{subtotal:,.0f}")
print(f"PPN 11%       : Rp{ppn:,.0f}")
print(f"Total         : Rp{total:,.0f}")
print(f"Uang Bayar    : Rp{bayar:,.0f}")

print("-" * 50)
print("STATUS VOUCHER")

print(f"Dapat Voucher : {dapat_voucher}")

print("-" * 50)
print(f"Uang Kembali  : Rp{kembali:,.0f}")

print("\nRINCIAN PECAHAN UANG")
print("-" * 50)

print(f"Rp50.000      : {pecahan_50rb} lembar")
print(f"Rp20.000      : {pecahan_20rb} lembar")
print(f"Rp10.000      : {pecahan_10rb} lembar")
print(f"Rp5.000       : {pecahan_5rb} lembar")
print(f"Rp2.000       : {pecahan_2rb} lembar")
print(f"Rp1.000       : {pecahan_1rb} lembar")

print("-" * 50)
print("     TERIMA KASIH TELAH BERBELANJA")
print("          DI TOKO PIXELBYTE")
print("=" * 50)
