dic1 = {}
n1 = int(input(f"¿De cuantos elementos sera el diccionario 1?:" ))

for i in range(n1):
    clave = input(f"Ingrese la clave {i+1} del diccionario 1 :")
    valor = input(f"ingrese el valor de ?'{clave}': ")

    if valor.isdigit():
        valor = int(valor)

    dic1[clave] = valor

dic2 = {}
n2 = int(input("\¿De cuantos elementos sera el diccionarion 2?"))

for i in range(n2):
    clave = input(f"Ingrese lla clave {i+1} del diccionario 2:")
    valor = input(f"Ingrese el valor de '{clave}':")

    if valor.isdigit():
        valor = int(valor)

    dic2[clave] = valor

    resultado = {}

for clave in dic1:
        if clave in dic2:
            resultado[clave] = [dic1[clave]], dic2[clave]
        else:
            resultado[clave] = [dic1[clave]]

for clave in dic2:
     if clave not in resultado:
          resultado[clave] = [dic2[clave]]


print("\nDiccionario 1:", dic2)
print("Diccionario 2:", dic2)
print("diccionario combiando", resultado)

