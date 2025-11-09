# Sukurti klasę Actor.
# Properties: # name # surname # birth_year # (extra, films list)
# naudojame __str___ atspausdinimui

# sukurti 3 objektus su reikšmėmis naudojantis tuščiu konstruktoriu, ir tris naudojantis pilnu
# konstuktoriu. sudėti juos į aktorių masyvą.
# prasukti ciklą per masyvą ir atspausdinti aktorius (jei aktoriai turi filmus atspausti ir juos)

from Actor import Actor
# 3 objektai su tuščiomis konstruktoriumis

aktorius1 = Actor()
print(aktorius1)
aktorius1.name = "Leonardo"
aktorius1.surname = "DiCaprio"
aktorius1.birth_year = 1974
aktorius1.films = ["Titanic"]

aktorius2 = Actor()
aktorius2.name = "Vidas"
aktorius2.surname = "Bareikis"
aktorius2.birth_year = 1986
aktorius2.films = ["Zero II", "Kunigo naudą velniai gaudo" ,"Redirected" ]

aktorius3 = Actor()
aktorius3.name = "Juozas"
aktorius3.surname = "Budraitis"
aktorius3.birth_year = 1940
aktorius3.films = ["Niekas nenorėjo mirti"]

# 3 objektai su  pilnu konstruktoriumi
aktorius4 = Actor("Mantas", "Jankavičius", 1980, ["Tadas Blinda"])
aktorius5 = Actor("Rimantė", "Valiukaitė", 1970, ["Milijoneriaus Palikimas"])
aktorius6 = Actor("Algimantas","Masiulis", 1931, ["Niekas nenorėjo mirti"])

actors = [aktorius1, aktorius2, aktorius3, aktorius4, aktorius5, aktorius6]
for actor in actors:
    print(actor)
    print("-" * 30)