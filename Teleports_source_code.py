# ---------------------------------------------
#Môj skript rieši časť A,B. 
# ---------------------------------------------

import random

# Zadané parametre
n = int(input("Zadaj parameter n (veľkosť hracieho poľa): "))  # Veľkosť hracieho poľa zadaná používateľom
k = 1  # Počet hráčov (podporovaný iba jeden hráč)

# Podmienky pre správne zadanie
if n < 5 or n > 10:
    raise ValueError("Parameter n musí byť medzi 5 a 10 (vrátane).")

# Hracie pole 
# Každé políčko je reprezentované ako zoznam symbolov
hracie_pole = []
for i in range(n):
    riadok = []
    for j in range(n):
        riadok.append([])
    hracie_pole.append(riadok)

# Pozície teleportov
pozitivne_teleporty = []  # Zoznam pozitívnych teleportov
negativne_teleporty = []  # Zoznam negatívnych teleportov

# Počiatočné pozície hráčov
pozicie_hracov = [(0, 0)] * k  # Každý hráč začína na (0, 0)
figurky = [str(i+1) for i in range(k)]  # Označenie figúrok hráčov

# Pridanie cieľového políčka podľa hodnoty n
# Ak je n párne, cieľ je v ľavom dolnom rohu, inak v pravom dolnom rohu
if n % 2 == 0:
    hracie_pole[n - 1][0].append('*')
else:
    hracie_pole[n - 1][n - 1].append('*')


# ---------------------------------------------
# Funkcie
# ---------------------------------------------

# Prevedie pozíciu v dvojrozmernom poli na lineárnu pozíciu (ako v jednorozmernom poli)
def lin_pozicia(riadok, stlpec):
    if riadok % 2 == 0:
        return riadok * n + stlpec  # Párny riadok: zľava doprava
    else:
        return riadok * n + (n - 1 - stlpec)  # Nepárny riadok: sprava doľava

# Náhodný hod kockou (1 až 6)
def hod_kockou():
    return random.randint(1, 6)

# Pohyb hráča na hracom poli
def pohyb_hraca(prva_pozicia, druha_pozicia, hod):
    for i in range(hod):  # Postupný pohyb o počet políčok zodpovedajúci hodu
        if prva_pozicia % 2 == 0:  # Párny riadok
            if druha_pozicia + 1 < n:
                druha_pozicia += 1
            else:
                prva_pozicia += 1  # Presun na ďalší riadok
        else:  # Nepárny riadok
            if druha_pozicia - 1 >= 0:
                druha_pozicia -= 1
            else:
                prva_pozicia += 1  # Presun na ďalší riadok
        if prva_pozicia >= n:  # Ochrana proti prekročeniu posledného riadku
            break
    return prva_pozicia, druha_pozicia

# Teleportácia hráča, ak sa nachádza na políčku s teleportom
def teleport(prva_pozicia, druha_pozicia):
    # Kontrola pozitívneho teleportu
    for teleport in pozitivne_teleporty:
        if (prva_pozicia, druha_pozicia) == teleport['start']:
            print(f"Pozitívny teleport {teleport['symbol']} z [{prva_pozicia}, {druha_pozicia}] na {teleport['end']}")
            return teleport['end']
    # Kontrola negatívneho teleportu
    for teleport in negativne_teleporty:
        if (prva_pozicia, druha_pozicia) == teleport['end']:
            print(f"Negatívny teleport {teleport['symbol']} z [{prva_pozicia}, {druha_pozicia}] na {teleport['start']}")
            return teleport['start']
    return (prva_pozicia, druha_pozicia)

# Inicializácia teleportov na hracom poli
def inicializacia_teleportov():
    i = 0
    zoznam_pozitiv = ["A", "B", "C", "D", "E"]  # Symboly pozitívnych teleportov
    zoznam_negativ = ["a", "b", "c", "d", "e"]  # Symboly negatívnych teleportov

    while i < n // 2:  # Počet teleportov je polovica veľkosti hracieho poľa
        # Pozitívny teleport - začiatok
        while True:
            prva_pozicia_pozitiv_zaciatok = random.randint(0, n - 1)
            druha_pozicia_pozitiv_zaciatok = random.randint(0, n - 1)
            if (
                hracie_pole[prva_pozicia_pozitiv_zaciatok][druha_pozicia_pozitiv_zaciatok] == [] and 
               (prva_pozicia_pozitiv_zaciatok, druha_pozicia_pozitiv_zaciatok) != (0, 0)
            ):
                zaciatok_lin = lin_pozicia(prva_pozicia_pozitiv_zaciatok, druha_pozicia_pozitiv_zaciatok)
                break

        # Pozitívny teleport - koniec
        while True:
            prva_pozicia_pozitiv_koniec = random.randint(0, n - 1)
            druha_pozicia_pozitiv_koniec = random.randint(0, n - 1)
            if (hracie_pole[prva_pozicia_pozitiv_koniec][druha_pozicia_pozitiv_koniec] == [] and 
               (prva_pozicia_pozitiv_koniec, druha_pozicia_pozitiv_koniec) != (0, 0)
            ):
                koniec_lin = lin_pozicia(prva_pozicia_pozitiv_koniec, druha_pozicia_pozitiv_koniec)
                if koniec_lin > zaciatok_lin:
                    break

        # Uloženie pozitívneho teleportu
        pozitivne_teleporty.append({
            'symbol': zoznam_pozitiv[i],
            'start': (prva_pozicia_pozitiv_zaciatok, druha_pozicia_pozitiv_zaciatok),
            'end': (prva_pozicia_pozitiv_koniec, druha_pozicia_pozitiv_koniec)
        })
        hracie_pole[prva_pozicia_pozitiv_zaciatok][druha_pozicia_pozitiv_zaciatok].append(zoznam_pozitiv[i])
        hracie_pole[prva_pozicia_pozitiv_koniec][druha_pozicia_pozitiv_koniec].append(zoznam_pozitiv[i])

        # Negatívny teleport - koniec
        while True:
            prva_pozicia_negativ_koniec = random.randint(0, n - 1)
            druha_pozicia_negativ_koniec = random.randint(0, n - 1)
            if (hracie_pole[prva_pozicia_negativ_koniec][druha_pozicia_negativ_koniec] == [] and 
               (prva_pozicia_negativ_koniec, druha_pozicia_negativ_koniec) != (0, 0)
            ):
                koniec_lin = lin_pozicia(prva_pozicia_negativ_koniec, druha_pozicia_negativ_koniec)
                break
        # Negatívny teleport - začiatok
        while True:
            prva_pozicia_negativ_zaciatok = random.randint(0, n - 1)
            druha_pozicia_negativ_zaciatok = random.randint(0, n - 1)
            if (hracie_pole[prva_pozicia_negativ_zaciatok][druha_pozicia_negativ_zaciatok] == [] and 
               (prva_pozicia_negativ_zaciatok, druha_pozicia_negativ_zaciatok) != (0, 0)
            ):
                zaciatok_lin = lin_pozicia(prva_pozicia_negativ_zaciatok, druha_pozicia_negativ_zaciatok)
                if zaciatok_lin < koniec_lin:
                    break
        # Uloženie negativneho teleportu
        negativne_teleporty.append({
            'symbol': zoznam_negativ[i],
            'start': (prva_pozicia_negativ_zaciatok, druha_pozicia_negativ_zaciatok),
            'end': (prva_pozicia_negativ_koniec, druha_pozicia_negativ_koniec)
        })
        hracie_pole[prva_pozicia_negativ_zaciatok][druha_pozicia_negativ_zaciatok].append(zoznam_negativ[i])
        hracie_pole[prva_pozicia_negativ_koniec][druha_pozicia_negativ_koniec].append(zoznam_negativ[i])

        i += 1

# Vykresľovanie hracieho poľa
def vykresli_hracie_pole(prva_pozicia_hraca, druha_pozicia_hraca):
    print(" ")
    print(" ", " ".join(map(str, range(n))))  # Horné indexy políčok
    for idx, riadok in enumerate(hracie_pole):
        riadok_na_vypis = []
        for j, policko in enumerate(riadok):
            if idx == prva_pozicia_hraca and j == druha_pozicia_hraca:
                riadok_na_vypis.append('1')  # Zobraz hráča na jeho aktuálnej pozícii
            else:
                if policko == []:
                    riadok_na_vypis.append('.')  # Prázdne políčko
                else:
                    riadok_na_vypis.append(''.join(policko))  # Symboly na políčku
        print(idx, " ".join(riadok_na_vypis))  # Index riadku a jeho obsah

# Hlavná hra
def hra():
    prva_pozicia_hraca = 0
    druha_pozicia_hraca = 0

    print("Začiatok: Hráč je na pozícii [0, 0]")

    while True:
        vykresli_hracie_pole(prva_pozicia_hraca, druha_pozicia_hraca)
        
        while True:
            print(" ")
            input("Stlač ENTER pre hod kockou...")
            hod = hod_kockou()
            print(f"Hodili ste: {hod}")

            # Počet políčok do cieľa
            posledny_riadok = n - 1
            posledny_stlpec = 0 if n % 2 == 0 else n - 1
            potrebny_pohyb = abs(lin_pozicia(prva_pozicia_hraca, druha_pozicia_hraca) -
                                lin_pozicia(posledny_riadok, posledny_stlpec))

            if hod > potrebny_pohyb:
                print(f"Hodili ste {hod}, čo je viac ako potrebný počet {potrebny_pohyb}. Skúste znova.")
                continue
            
            #Pohyb
            prva_pozicia_hraca, druha_pozicia_hraca = pohyb_hraca(prva_pozicia_hraca, druha_pozicia_hraca, hod)
            #Teleport
            prva_pozicia_hraca, druha_pozicia_hraca = teleport(prva_pozicia_hraca, druha_pozicia_hraca)

            #Pozícia
            print(f"Nová pozícia hráča: [{prva_pozicia_hraca}, {druha_pozicia_hraca}]")

            #Štart
            if druha_pozicia_hraca != 0:
                hracie_pole[0][0] = "+"

            if '*' in hracie_pole[prva_pozicia_hraca][druha_pozicia_hraca]:
                vykresli_hracie_pole(prva_pozicia_hraca, druha_pozicia_hraca)
                print("Gratulujem, vyhrali ste!")
                return

            if hod != 6:
                break

inicializacia_teleportov()
hra()
