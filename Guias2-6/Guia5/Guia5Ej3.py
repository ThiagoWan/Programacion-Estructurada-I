notas = []
for i in range(40):
    fila = []
    print(f"\nAlumno {i+1}")
    for j in range(5):
        nota = float(input(f"Ingrese nota {j+1}: "))
        fila.append(nota)
    notas.append(fila)

for i in range(40):
    promedio = sum(notas[i]) / 5
    print(f"Promedio del alumno {i+1}: {promedio:.2f}")