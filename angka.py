# tebak angka menggunakan
# 1. while true
# 2. conditional
# 3. break & continue

import os
import time
import random

while True:
    print("Tebak Angka!")
    print("--Rule--")
    print("kurang berarti angka Pilihanmu kurang dari target")
    print("Kelebihan berarti angka pilihanmu terlalu besar dari target.")
    print("--Menu--")
    print("1. Main")
    print("2. Keluar")
    cois = int(input("= "))

    if cois == 1:
        print("Mulai!")
        tebak = random.randint(1, 5)
        while True:
            masuk = int(input("Berapa angkanya! = "))
            if masuk == tebak:
                print("ASEKK KETEBAK")
                print("Angkanya adalah =", tebak)
                break
            elif masuk < tebak:
                print("Masih kecil, tambahin Dikit lagi!")
            elif masuk > tebak:
                print("besar Banget, kurangi Kurangin Dikit Boss!")
            elif masuk < 5:
                break
    elif cois == 2:
        print("Tamat ")
        break
    else:
        print("Salah")