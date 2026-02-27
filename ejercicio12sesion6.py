print("lista de tuplas".upper())
puntos = []

n = int(input("¿Cuántos puntos en el espacio desea introducir?: "))

for i in range(n):
    print(f"\nPunto {i+1}")

    x = float(input("Ingrese coordenada x: "))
    y = float(input("Ingrese coordenada y: "))
    z = float(input("Ingrese coordenada z: "))

    if x > 0 and y > 0 and z > 0:
        octante = 1
    elif x < 0 and y > 0 and z > 0:
        octante = 2
    elif x < 0 and y < 0 and z > 0:
        octante = 3
    elif x > 0 and y < 0 and z > 0:
        octante = 4
    elif x > 0 and y > 0 and z < 0:
        octante = 5
    elif x < 0 and y > 0 and z < 0:
        octante = 6
    elif x < 0 and y < 0 and z < 0:
        octante = 7
    elif x > 0 and y < 0 and z < 0:
        octante = 8
    else:
        octante = "Origen o sobre un plano"

    punto = (x, y, z, octante)

    puntos.append(punto)


print("\n--- RESULTADOS ---\n")

for punto in puntos:
    x, y, z, octante = punto
    print(f"El punto ({x}, {y}, {z}) pertenece al octante {octante}")
