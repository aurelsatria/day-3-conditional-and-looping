# Take Home Test - Berapa Langkah Menuju 1?
# Baca instruksi lengkap di README.md.

# n = int(input("Masukkan bilangan bulat positif: "))

# TODO: cetak "steps = <jumlah langkah>" dan "peak = <nilai terbesar>"
#       atau cetak "invalid" jika n bukan bilangan positif


# user input
n = int(float(input("Masukkan bilangan bulat positif: ")))

# declare init variables
steps: int = 0
peak: int = 0

if n <= 0:  # validate => n must be a positive round number
    print("invalid")
else:
    while True:
        if n != 1:
            if n % 2 == 0:  # handle even number
                n //= 2
                steps += 1
                if peak < n:
                    peak = n
            else:  # handle odd number
                n = (n * 3) + 1
                steps += 1
                if peak < n:
                    peak = n
        else:
            # print output and stop the loop
            print(f"`steps = {steps}` dan `peak = {peak}`")
            break
