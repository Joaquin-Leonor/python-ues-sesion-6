print("Números complejos")
datos = []

n = int(input("¿Cuántos números complejos desea ingresar?: "))

for i in range(n):
    print(f"\nNúmero complejo {i+1}")


    real = float(input("Parte real: "))
    imag = float(input("Parte imaginaria: "))

    numero = complex(real, imag)

    opuesto = -numero

    conjugado = numero.conjugate()

    tupla = (numero, opuesto, conjugado)


    datos.append(tupla)


print("\n--- RESULTADOS ---\n")

for t in datos:
    print(t)
