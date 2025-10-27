#Programm "Veejoomise kalkulaator"
""" 
Arstid soovitavad juua päevas 2 liitrit vett.
Kirjuta programm, mis küsib kasutajalt, kui palju klaase vett ta juba joonud on. Oletame, et üks klaas = 250 ml.
Programm arvutab, mitu protsenti päevanormist on täidetud, ja annab tagasisidet:
Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“
Kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“
Kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“ 
"""

#Alusta programmi.
#Küsi kasutajalt: „Mitu klassi vett oled täna joonud?".
#Salvesta vastus muutujasse klaasid.
#Arvuta joodud vee hulk millimeetrites: vesi_ml = klaasid *250
#Arvuta päevase normi protsent: protsenti = (vesi_ml / 2000) * 100
# Kui protenti < 50: „Joo rohkem vett, keha vajab seda!“
# Kui protsenti < 100: „Tubli, jätka samas vaimus!“
# Kui protsenti ≥ 100: „Suurepärane, oled oma päevase eesmärgi täitnud!“
# Lõpeta programm.

klaasid = float(input("Mitu klaasi vett oled täna joonud? (1 klaas = 250 ml): "))
vesi_ml = klaasid * 250
protsenti = (vesi_ml / 2000) * 100

print(f"Oled joonud {vesi_ml:.0f} ml vett ({protsenti:.1f}%).")

if protsenti < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsenti < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")