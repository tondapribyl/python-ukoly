import urllib.request

URL = "http://voskh.cz/envirotyden/index.php?lokalita=kutnahora"

odpoved = urllib.request.urlopen(URL)               # otevreni komunikace (uvedeni objektu pro cteni pomoci https)

pocet_dni = 0
celkem_srazek = 0 
radek = odpoved.readline()                          # precteni dat řádku

while bool(radek):
    text = radek.decode("utf-8").strip()
    srazka = float(text)
    if srazka>=0:
        celkem_srazek += srazka
        pocet_dni += 1
    radek = odpoved.readline()

odpoved.close()                                     # uzavreni komunikace
print(f"Celkový počet srážek: {celkem_srazek}")
print(f"Počet dní: {pocet_dni}")
print(f"Průměrné denní srážky: {celkem_srazek / pocet_dni}")
