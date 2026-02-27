print("Recibidor de dos listas".upper())
def analizar_listas(arr1, arr2):

    set1 = set(arr1)
    set2 = set(arr2)

    ambas = set1 & set2

    una_sola = set1 ^ set2

    resto_arr1 = set1 - set2

    resto_arr2 = set2 - set1

    print("\n--- RESULTADOS ---")
    print("Elementos en ambas listas:", len(ambas))
    print("Elementos en una sola lista:", len(una_sola))
    print("Restantes en arr1:", len(resto_arr1))
    print("Restantes en arr2:", len(resto_arr2))


arr1 = []
arr2 = []

n1 = int(input("¿Cuántos elementos tendrá la lista 1?: "))
for i in range(n1):
    elem = input(f"Ingrese elemento {i+1} de la lista 1: ")
    arr1.append(elem)

n2 = int(input("\n¿Cuántos elementos tendrá la lista 2?: "))
for i in range(n2):
    elem = input(f"Ingrese elemento {i+1} de la lista 2: ")
    arr2.append(elem)



analizar_listas(arr1, arr2)
