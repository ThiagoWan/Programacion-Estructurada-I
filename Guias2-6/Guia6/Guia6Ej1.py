def comparar_hermanos(e1, e2):
    if e1 > e2:
        return f"Hermano 1 es mayor por {e1 - e2} años."
    elif e2 > e1:
        return f"Hermano 2 es mayor por {e2 - e1} años."
    else:
        return "Ambos hermanos tienen la misma edad."


edades = []

for i in range(1, 3):
    edad = int(input(f"Ingrese la edad del hermano {i}: "))
    edades.append(edad)

resultado = comparar_hermanos(edades[0], edades[1])

print(resultado)