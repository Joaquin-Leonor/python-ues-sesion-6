print("tupla".upper())
palabras_lista = []

while True:
    palabra = input("Introduce una palabra (vacío para terminar): ")

    if palabra == "":
        break

    palabras_lista.append(palabra)

palabras = tuple(palabras_lista)

print("\nTupla de palabras:", palabras)


if len(palabras) > 0:
    primera, *medio, ultima = palabras

    print("Primera palabra:", primera)
    print("Última palabra:", ultima)
else:
    print("No se introdujeron palabras.")
