def aprobadox(n1, n2, n3):
    promedio = (n1 + n2 + n3) / 3
    if n1 > 4 and n2 > 4 and n3 > 4 and promedio >= 7:
        return "El alumno está aprobado"
    else:
        return "El alumno está desaprobado"


notas = []

for i in range(1, 4):
    nota = float(input(f"Ingrese la nota {i}: "))
    notas.append(nota)

resultado = aprobadox(notas[0], notas[1], notas[2])

print(resultado)