import os
os.system("cls")

def bank_hisob(depozit, foiz, yil):
    yakuniy_summa = depozit + (depozit * foiz / 100 * yil)
    return yakuniy_summa

print(bank_hisob(10000, 24, 3))  