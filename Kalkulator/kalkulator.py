def kalkulator_sederhana():
    print("=== KALKULATOR SEDERHANA ===")
    print("Operasi yang tersedia:")
    print("+ : Penjumlahan")
    print("- : Pengurangan")
    print("* : Perkalian")
    print("/ : Pembagian")
    print("** : Pangkat")
    print("% : Modulus")
    print("exit : Keluar")
    
    while True: #selama kondisi BENAR" atau "terus lakukan SELAMANYA"

        try:
            # Input dari pengguna
            operasi = input("\nMasukkan operasi (+, -, *, /, **, %, exit): ").strip()
            
            if operasi.lower() == 'exit':
                print("Terima kasih telah menggunakan kalkulator!") #jika memasukkan input exit maka akan muncul print ini
                break
            
            if operasi not in ['+', '-', '*', '/', '**', '%']: 
                print("Operasi tidak valid!")   #jika memasukkan input selain operasi maka akan muncul print ini
                continue
            
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            
            # Proses perhitungan
            if operasi == '+':
                hasil = angka1 + angka2
            elif operasi == '-':
                hasil = angka1 - angka2
            elif operasi == '*':
                hasil = angka1 * angka2
            elif operasi == '/':
                if angka2 == 0:
                    print("Error: Tidak bisa membagi dengan nol!")
                    continue
                hasil = angka1 / angka2
            elif operasi == '**':
                hasil = angka1 ** angka2
            elif operasi == '%':
                hasil = angka1 % angka2
            
            # Tampilkan hasil
            print(f"Hasil: {angka1} {operasi} {angka2} = {hasil}")
            
        except ValueError:
            print("Error: Masukkan angka yang valid!")
        except Exception as e:
            print(f"Terjadi error: {e}")

# Jalankan kalkulator
kalkulator_sederhana()

# float -> lebih fleksibilitas dan cocok untuk kalkulator di banding int 
# float -> lebih spesifik digunakan untuk angka desimal/koma

# if ->jika operasi pertama adalah + maka penjumlahan
# elif ->lain jika operasi setelah pertama - maka pengurangan
# setelah if gunakan elif 
# dan jika if salah maka akan lanjut ke elif pertama jika elif pertama salah
# maka akan lanjut ke elif berikutnya dan seterusnya

# Ketika terjadi masalah, except akan menangkapnya dan mencegah program "crash"
# Exception = SEMUA JENIS ERROR yang tidak tertangkap oleh ValueError
# as e = "sebagai e" = menyimpan info error ke variabel e

# urutan
# expect ValueError -> +Duluan = eror yang spesifik
# expect expection  as e -> +Belakangan = menangkap sisa eror