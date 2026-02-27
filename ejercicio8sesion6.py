import urllib.request
import json

url = "http://dragonball-api.com/api/characters?limit=100"



with urllib.request.urlopen(url) as response:
    data = json.loads(response.read().decode())


razas = {}

for personaje in data["items"]:
    nombre = personaje["name"]
    raza = personaje["race"]
    ki = personaje["ki"]

    try:
        ki = float(ki.replace(".", "").replace(",", ""))
    except:
        ki = 0

    
    if raza not in razas:
        razas[raza] = {
            "personajes": [],
            "suma_ki": 0,
            "cantidad": 0
        }

    
    razas[raza]["personajes"].append((nombre, ki))
    razas[raza]["suma_ki"] += ki
    razas[raza]["cantidad"] += 1



for raza in razas:
    print(f"\nRaza: {raza}")
    print("-" * 40)

    for nombre, ki in razas[raza]["personajes"]:
        print(f"Nombre: {nombre} | Ki: {ki}")

    promedio = 0
    if razas[raza]["cantidad"] > 0:
        promedio = razas[raza]["suma_ki"] / razas[raza]["cantidad"]

    print(f"\nPromedio de Ki: {promedio:.2f}")
