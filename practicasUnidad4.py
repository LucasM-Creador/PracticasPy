import random

numero_secreto = random.randint(0,100)
cantidadIntentos = 0
cantidadMaxIntentos = 5
adivinado = False

print("Bienvenido al juego de adivinar al numerito")

while not adivinado and cantidadIntentos < cantidadMaxIntentos: 
    entrada = input("Numero entre el 0 al 100 : ")
    numero = int(entrada)
    
    if numero == numero_secreto:
       print("Adivinaste")
       adivinado = True

    elif numero < numero_secreto:
        print("El numero es mayor al ingresado")
    else:
        print("El numero es menor al ingresado")

    cantidadIntentos += 1

if not cantidadIntentos < cantidadMaxIntentos: 
    print("Perdiste, no lo lograste. El numero Secreto era ", numero_secreto)
