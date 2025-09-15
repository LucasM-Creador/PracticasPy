# Estructuras de control condicionales
# If, elif, else

x = 1

if x > 0:
    print("EX es un numero positivo")
elif x < 0:
    print("X es negativo")
else:
    print("X es igual a 0")

# While (mientras ... se cumpla una condicion)

contador = 0

while contador <= 5:
    print("El contador es: ", contador)
    contador += 1

print(contador)


# Bucle For

for i in range(1, 11, 2):
    print(i)


# Try, except, finally: Manejo de errores

a = 10
b = 0

try:        #Intenta hacer algo
    resultado = a/b
    print(resultado)
except ZeroDivisionError:       #Si tiene un error lo maneja 
    print("No se puede dividir por cero")
finally:            #Se ejecuta siempre
    resultado = 0


# Palabras clave dentro de las estructuras de control 

# Brac: 

contador = 0 
prohibido = 23

while contador < 25:
    print(contador)
    if contador == prohibido:
        break
    contador += 1

print(contador)

for i in range (1,10): 
    if i % 2 == 1:
        continue
    print (i)

edad = 19 

if edad > 18: 
    print("Puede ingresar")
elif edad == 18: 
    pass
else:
    print("No tiene edad suficiente")