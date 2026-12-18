# Examen: 1.ªo evaluacion - Intermitentes del coche
# Empieza sin parpadeo: un solo print del chasis en cada opcion. Cuando
# todo funcione, copia y pega este esquema para hacer el parpadeo.

'''
Nombre: Timoteo
Apellidos: Brovenko
Fecha: 27/11/26
Objetivo: Preguntar y enseñar los chasis que esten funcionando
'''
import os
import time

# print(".----/\----.")    # apagados
# print("#----/\----#")    # los dos encendidos
# print(".----/\----#")    # solo el derecho
# print("#----/\----.")    # solo el izquierdo
''' parpadeo
os.system("clear")
print("#----/\----#")
time.sleep(1)
os.system("clear")
print(".----/\----.")
time.sleep(1)
os.system("clear")
print("#----/\----#")
time.sleep(1)
os.system("clear")
print(".----/\----.")
time.sleep(1)
'''


# CONSTANTES
DER = "der"
IZQ = "izq"
MENU = '''
=== INTERMITENTES ===
0. Ninguno
1. Uno (derecho o izquierdo)
2. Los dos (emrgencia)
'''
# Valores str para cada posible forma de chasis
CHASIS_0_0 = ".----/\----."
CHASIS_0_1 = ".----/\----#"
CHASIS_1_0 = "#----/\----."
CHASIS_1_1 = "#----/\----#"

# La cantidad de parpadeos de la fucnion parpadeo
CANT_PARPADEO = 2
#VARIABLES
# Chasis por defecto -1. 0 apagado, 1 encendido izquierdo, 2 encendido derecho, 3 encendidos los dos
chasis = -1
# Variable para elegir entre izquierda (iza) y derecha (der). Valor por defecto ""
direccion = ""
# Tiempo a dormir. Uso en la fucion parpadeo
time_to_sleep = 1
# FUCIONES
# parpadeo, admite un int con el estado final del chasis (ver todas las opciones en la explicacion de la variable chasis)
def parpadeo (estado):
    # Variable loscal
    str_encendido = ""

    if estado == 0:
        str_encendido = CHASIS_0_0
    elif estado == 1:
        str_encendido = CHASIS_1_0
    elif estado == 2:
        str_encendido = CHASIS_0_1
    elif estado == 3:
        str_encendido = CHASIS_1_1
    else:
        print ("Eror de funcion parpadeo.")
        return 0
    # Bucle para imprimir la cantidad que queramos los parpadeos
    i = 0
    while i != CANT_PARPADEO:
        os.system("clear")
        print(str_encendido)
        time.sleep(time_to_sleep)
        os.system("clear")
        print(CHASIS_0_0)
        time.sleep(time_to_sleep)
        i = i + 1

# Inicio
while True:
    # Imprimir menu i pregunatar la cantidad de chasis
    print (MENU)
    respuesta = input ("Cuantos intermitientes queres encendidos (0, 1, 2)?: ")

    # Comprovacion de input
    # Que no es un digito
    if not respuesta.isdigit():
        print ("[ERROR] Escribe un numero")
        # paramos el programa
        exit (0)

    # Convertimos la respuesta a int para la siguientes comprovaciones
    respuesta = int(respuesta)

    # Que es mayor de dos
    if respuesta > 2:
        print (CHASIS_0_0)
        # Embio al principio del bucle
        continue
    # Igual a cero
    elif respuesta == 0:
        chasis = 0
        # Salimos del bucle
        break
    # Igual a dos
    elif respuesta == 2:
        chasis = 3
        break
    # Iguañ a uno. pregunatos qual de los dos lados
    elif respuesta == 1:
        direccion = input ("Cual? Derecho (der) o izquierdo (izq): ").lower()
        #comprovaciones
        # Respuesta mayor que 3 simbolos
        if len(direccion) > 3:
            print ("[ERROR] Escribe exactamente 3 letras")
            # paramos el programa
            exit (0)
        # es ezquierdo
        elif direccion == IZQ:
            chasis = 1
            break
        # es derecho
        elif direccion == DER:
            chasis = 2
            break
        # ninguno de los dos
        else:
            print ("[ERROR] Escribe der o izq")
            # paramos el programa
            exit (0)

# Ensañar las chasis
parpadeo (chasis)