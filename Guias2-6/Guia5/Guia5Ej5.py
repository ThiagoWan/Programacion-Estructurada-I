matriz = [[0 for _ in range(4)] for _ in range(4)]

for i in range(4):
    print(f"\nAlumno {i+1}")
    for j in range(3):
        matriz[i][j] = float(input(f"Ingrese nota {j+1}: "))
    matriz[i][3] = sum(matriz[i][:3]) / 3  # Promedio

print("\nNotas y Promedios:")
print("Nota1 Nota2 Nota3 Promedio")
for i in range(4):
    print(f"{matriz[i][0]:>5} {matriz[i][1]:>5} {matriz[i][2]:>5} {matriz[i][3]:>7.2f}")