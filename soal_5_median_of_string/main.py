# Soal 4: Median of String
# Baca instruksi lengkap di README.md pada folder ini.

# s = input()

# Tulis kodemu di bawah ini.
# 1. Urutkan dulu karakter-karakter pada s.
# 2. Tampilkan karakter tengah (median) dari hasil urutan tersebut dengan print().


s = input()

if s == "":
    print("")
else:
  s_sorted = sorted(s)
  length_s_sorted = len(s_sorted)
  # print(s_sorted)
  if (length_s_sorted %2 == 0):
    print(f"{s_sorted[(length_s_sorted // 2) - 1]}{s_sorted[length_s_sorted // 2]}")
  else:
    print(s_sorted[length_s_sorted // 2])
