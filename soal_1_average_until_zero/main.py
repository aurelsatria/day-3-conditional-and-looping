# Soal 2 - Rata-rata Sampai Angka 0
# Baca instruksi lengkap di README.md pada folder ini.

# TODO: minta bilangan bulat berulang kali sampai user memasukkan 0,
#       lalu cetak rata-ratanya (angka 0 tidak ikut dihitung)


# number = int(input("Masukan angka: "))

# numbers = []

# while number != 0:
#     numbers.append(number)
#     number = int(input("Masukan angka lain: "))

# if number == 0:
#     if len(numbers) == 0:
#         average = 0
#         print(f"Average: {average}")
#     else:
#         average = sum(numbers) / len(numbers)
#         print(f"Average: {average}")

#############################################################################

jumlah = 0
banyak_data = 0
rata_rata = 0

input_user = int(input("Masukan angka: "))

while input_user != 0:
    jumlah += input_user
    banyak_data += 1
    input_user = int(input("Masukan angka: "))
else:
    rata_rata = jumlah / banyak_data

print("Rata-Rata:", rata_rata)
