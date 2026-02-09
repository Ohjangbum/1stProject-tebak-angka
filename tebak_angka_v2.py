import random

angka_rahasia = random.randint(1, 10)
sudah_benar = False

print("--- GAME TEBAK ANGKA VIBE ---")

percobaan = 0

while sudah_benar == False:
    tebakan = int(input('Tebak angka 1-10: '))
    percobaan += 1

    jarak = abs(tebakan - angka_rahasia)
    if jarak <= 2 and tebakan != angka_rahasia:
        print("Dikit lagi! Angkanya deket banget.")

    if tebakan == angka_rahasia:
        print("Selamat! Tebakan kamu benar.")
        sudah_benar = True
    else:
        print("Tebakan kamu salah. Coba lagi.")