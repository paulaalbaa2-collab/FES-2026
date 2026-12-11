###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

def saludar_a(nom, salutacio = "Hola"):
    print(f"{salutacio}, {nom}!")
    
saludar_a("Paula")
saludar_a("Paula", "Bones")

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

def es_parell(numero):
    parell=False
    if numero % 2==0:
        parell=True
    
    return parell

tipus=es_parell(4)
print(f"El nombre és parell?: {tipus}")

# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

def mitjana(numeros):
    mitja=0
    suma=0
    for num in numeros:
        suma+=num
    mitja=suma/len(numeros)
    return mitja

mitja=mitjana([2,3,4,5])
print(mitja)

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot(*args):
    suma=0
    for num in args:
        suma+=num
    return suma

print(sumar_tot(2, 3))
print(sumar_tot(2, 3, 5, 2, 6))
print(sumar_tot(2, 3, 5, 4, 3, 2, 1, 3, 4, 5))

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

def taula_multiplicar(numero, limit=10):
    for num in range(numero, limit*numero+1, numero):
        print(num)
        
print(taula_multiplicar(7))

# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).

def mostrar_perfil(**kwargs):
   for clau, valor in kwargs.items():
       print(f"{clau}:{valor}") 
       
print(mostrar_perfil(nom ="paula", edat="19", grau="teleco"))

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.

def factorial(num):
    compt=1
    acum=1

    while compt<=num:
        acum=acum*compt
        compt+=1
    
    return acum

print(factorial(7))

def max_llista(numeros):
    max=numeros[0]

    for num in numeros:
        if max<num:
            num = max
    return max

print(max_llista([2, 3, 7, 9, 10]))

# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.

def comptar_vocals(text):
    compt=0
    text = text.lower()
    for lletra in text:
        if lletra in 'aeiou':
            compt+=1
    print(f"Hi ha {compt} vocals.")
    
txt=input("Escriu un text: ")
comptar_vocals(txt)

# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.

def minim_i_maxim(numeros):
    max= numeros[0]
    min=numeros[0]
    for num in numeros[1:]:
        if num>max:
            max = num
        elif num<min:
            min=num
        
    return min, max


    
min, max = minim_i_maxim([1,2,4,5,8,2])
print ("Máxim: {max}. Mínim: {min}")

        

# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.

def es_palindrom(text):
    comparacio=text[::-1]
    if comparacio==text:
        p=True
    else:
        p=False
    return p


pal=es_palindrom(txt)
print(pal)