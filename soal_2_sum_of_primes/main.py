# Soal 4 - Jumlah Bilangan Prima dalam Sebuah Range
# Baca instruksi lengkap di README.md pada folder ini.

# lower = int(input("Masukkan batas bawah: "))
# upper = int(input("Masukkan batas atas: "))

# TODO: cek apakah range valid, lalu cetak jumlah semua bilangan prima
#       dari lower sampai upper (lower dan upper ikut dihitung)


####################################################################################


# lower = int(input("Input a lower bound number: "))
# upper = int(input("Input a upper bound number: "))

# while True:
#     if (upper < lower) or (lower < 0):
#         print("Range not valid")
#         break

#     sum: int = 0
#     pembagi: int = 2

#     # while lower%pembagi == 0:
#     #     lower += 1

#     #     if lower < upper:
#     #         continue
#     #     else:
#     #         print(sum)

#     for i in range(lower, upper + 1):
#         if lower % pembagi == 0:
#             lower += 1

#             if lower < upper:
#                 continue
#             else:
#                 print(sum)
#                 break
#         else:
#             pembagi += 1

#             if pembagi < lower:
#                 continue
#             else:
#                 sum += lower
#                 pembagi = 2

#                 lower += 1

#                 if lower < upper:
#                     continue
#                 else:
#                     print(sum)
#                     break


####################################################################################


lower = 2
upper = 7


total = 0

for number in range(lower, upper + 1):
    for i in range(2, number + 1):
        if number % i != 0:
            print(number)
            print("masuk sini")
            continue
        elif number == i:
            total += number
            break
        elif number % i == 0:
            print("number", number)
            print("i", i)
            break


print(total)
