###
# EXERCICIS - Fitxers TXT
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###

# Exercici 1 - Bàsic - Desar un missatge
# Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
# Escriu tot el missatge amb mode w i recupera'l amb read().
# Entrada de prova, "Sensor de tensió actiu\n".
# llegir_missatge ha de retornar el mateix text amb el salt final.
# Cas límit, el missatge "" es recupera com "".

from pathlib import Path
from tempfile import TemporaryDirectory

missatge_inicial = "Sensor de tensió actiu\n"

def desar_missatge(ruta, missatge):
    with open(ruta, "w", encoding="utf-8") as fitxer:
        fitxer.write(missatge)
    
    
def llegir_missatge(ruta):
    with open(ruta, "r", encoding="utf-8") as fitxer:
        contingut=fitxer.read()
    return contingut
    
with TemporaryDirectory() as carpeta:
    ruta=Path(carpeta)/"missatge.txt"
    desar_missatge(ruta, missatge_inicial)
    miss=llegir_missatge(ruta)
    print(repr(miss))

# Exercici 2 - Bàsic - Comptar lectures
# Implementa comptar_lectures(ruta). Compta les línies que no queden buides
# després d'aplicar strip(), sense convertir-les a nombres.
# Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
# Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.
contingut_registre = "20.0\n\n21.5\n   \n"

def comptar_lectures(ruta):
    compt=0
    with open(ruta, "r", encoding="utf-8") as fitxer:
        for linia in fitxer:
            if linia.strip():
                compt+=1
    return compt
                
with TemporaryDirectory() as carpeta:
    ruta=Path(carpeta)/ "missatge2.txt"
    try:
        desar_missatge(ruta, contingut_registre)
        compt=comptar_lectures(ruta)
    except FileNotFoundError:
        print("Propaga FileNotFoundError")
    else:
        print(compt)
    
                

# Exercici 3 - Intermedi - Recuperar valors vàlids
# Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
# Si una línia genera ValueError, ignora-la i continua amb la següent.
# El contracte d'aquest exercici només inclou decimals finits o text invàlid.
# Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
# Cas límit, totes les línies invàlides o buides han de retornar [].
contingut_amb_error = "20.0\nerror\n\n22.0\n"

def llegir_valides(ruta):
    num=[]
    with open(ruta, "r", encoding="utf-8") as fitxer:
        for linia in fitxer:
            if linia.strip():
                try:
                    num.append(float(linia))
                except ValueError:
                    continue
    return num

with TemporaryDirectory() as carpeta:
    ruta=Path(carpeta) / "missatge3.txt"
    desar_missatge(ruta, contingut_amb_error)
    nou=llegir_valides(ruta)
    print(nou)
    
    
# Exercici 4 - Repte opcional - Registre acumulatiu
# Implementa afegir_esdeveniment(ruta, missatge) amb mode a.
# Cada crida afegeix el missatge i un salt de línia.
# Precondició, el missatge rebut no conté salts de línia.
# Amb un fitxer inicialment absent i les crides amb "Inici" i "Aturada",
# la lectura completa ha de donar "Inici\nAturada\n".
# Repetir "Inici" ha d'afegir una tercera línia, conservant les dues anteriors.
esdeveniments = ["Inici", "Aturada"]

def afegir_esdeveniment(ruta, missatge):
    with open(ruta, "a", encoding="utf-8") as fitxer:
        fitxer.write(f"{missatge}\n")
    with open(ruta, "r", encoding="utf-8") as fitxer:
        text=fitxer.read()
    return text

with TemporaryDirectory() as carpeta:
    ruta=Path(carpeta) / "missatge4.txt"      
    for esdeveniment in esdeveniments:
        text=afegir_esdeveniment(ruta, esdeveniment)
        print(text)
    text=afegir_esdeveniment(ruta, "Inici")
    print(text)
        

# Exercici 5 - Intermedi - Filtrar temperatures
# Implementa filtrar_temperatures(ruta_origen, ruta_desti, llindar).
# Llegeix les temperatures de ruta_origen i desa a ruta_desti només les que
# siguin iguals o superiors al llindar, una per línia i amb un decimal.
# Entrada, "18.5\n25.7\n27.3\n20.5\n" i llindar 25.0.
# La lectura del fitxer de destí ha de donar [25.7, 27.3].
# Si cap temperatura supera el llindar, el fitxer de destí ha d'existir buit.
temperatures_per_filtrar = "18.5\n25.7\n27.3\n20.5\n"
llindar_temperatures = 25.0

def filtrar_temperatures(ruta_origen, ruta_desti, llindar):
    with open(ruta_origen, "r", encoding="utf-8") as fitxer:
        with open(ruta_desti, "w", encoding="utf-8") as fitxer2:    
            for linia in fitxer:
                if linia.strip():
                    if float(linia) >= llindar:
                        fitxer2.write(linia)
        with open(ruta_desti, "r", encoding="utf-8") as fitxer:
            contingut=fitxer.read()
    return contingut

with TemporaryDirectory() as carpeta:
    ruta_origen=Path(carpeta) / "origen.txt"
    ruta_desti=Path(carpeta) / "desti.txt"
    with open(ruta_origen, "w", encoding="utf-8") as fitxer:
        fitxer.write(temperatures_per_filtrar)
    
    contingut=filtrar_temperatures(ruta_origen, ruta_desti, llindar_temperatures)
    print(contingut)
    

# Exercici 6 - Intermedi - Crear un resum d'un fitxer
# Implementa crear_resum(ruta_origen, ruta_resum).
# Llegeix temperatures i escriu un resum amb aquest format exacte:
# "Nombre de lectures: 4\nMínima: 18.5 °C\nMàxima: 27.3 °C\nMitjana: 23.0 °C\n"
# Entrada, "18.5\n25.7\n27.3\n20.5\n". Arrodoneix la mitjana a un decimal.
# El fitxer buit ha de produir només:
# "Nombre de lectures: 0\nNo hi ha dades per resumir.\n"

def crear_resum(ruta_origen, ruta_resum):
    temp=[]
    mitj=0
    with open(ruta_origen, "r", encoding="utf-8") as fitxer:
        for linia in fitxer:
            if linia.strip():
                temp.append(float(linia))
    
                
    if not temp:
        return 0, None, None, None
    else:        
    
        minim=min(temp)
        maxim=max(temp)
        compt=len(temp)
            
        for temperatura in temp:
            mitj+=temperatura
        mitj=round(mitj/compt,1)

        with open(ruta_resum, "w", encoding="utf-8") as fitxer:
            fitxer.write(str(temp))
        
        return compt, minim, maxim, mitj
        
with TemporaryDirectory() as carpeta:
    ruta_o=Path(carpeta) / "origen.txt"
    ruta_r=Path(carpeta) / "resum.txt"
    with open(ruta_o, "w", encoding="utf-8") as fitxer:
        fitxer.write("18.5\n25.7\n27.3\n20.5\n")
        
    c, min, max, mitj=crear_resum(ruta_o, ruta_r)
    if not c:
        print(f"Nombre de lectures: {c}\nNo hi ha dades per resumir.\n")
    else:
        print(f"Nombre de lectures: {c}\nMínima: {min} °C\nMàxima: {max} °C\nMitjana: {mitj} °C\n")
    
            
                    