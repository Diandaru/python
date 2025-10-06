# Data transaksi
nama_pembeli = input("nama pembeli : ")
kode_mainan = input("kode mainan : ")
harga = int(input("harga : "))  
jumlah_beli = int(input("jumlah beli : "))  
total = harga * jumlah_beli

# Menampilkan output
print("    TOKO MAXIMUM ANAK")
print("*******************************")
print()
print(f"    Maximum Name Pembeli : ({nama_pembeli})")
print(f"    Maximum Kode Mainan : ({kode_mainan})")
print(f"    Maximum Harga : ({harga})")
print(f"    Maximum Jumlah Beli : ({jumlah_beli})")
print("*******************************")
print()
print(f"    Name Pembeli = {nama_pembeli}") 
print(f"    Kode Kue    = {kode_mainan}")  
print(f"    Harga    = {harga}")
print(f"    Jumlah Beli  = {jumlah_beli}")
print(f"    Total    = {total}")