sueldos = []

for i in range(10):
    sueldo = float(input(f"Ingrese sueldo del empleado {i+1}: "))
    sueldos.append(sueldo)

print("Sueldos ingresados:")
for i, sueldo in enumerate(sueldos):
    print(f"Empleado {i+1}: ${sueldo:.2f}")

print(f"El mayor sueldo es: ${max(sueldos):.2f}")