import os
os.system("cls")

def kitoblarni_guruhlash(books):
    natija = {}

    for kitob, janr in books:
        if janr not in natija:
            natija[janr] = []
        natija[janr].append(kitob)

    return natija


books = [
    ("O'tkan kunlar", "Roman"),
    ("Mehrobdan chayon", "Roman"),
    ("Shum bola", "Povest"),
    ("Alkimyogar", "Roman"),
    ("Boy va kambag'al", "Hikoya"),
    ("Urush va tinchlik", "Roman"),
    ("Kecha va kunduz", "Roman"),
    ("Yulduzli tunlar", "Povest"),
    ("Qorako'z Majnun", "Hikoya"),
    ("Qalb ko'zi", "Hikoya")
]

print(kitoblarni_guruhlash(books))
