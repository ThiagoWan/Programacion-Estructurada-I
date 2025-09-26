def ordenar_numeros(a, b):
    if a < b:
        return f"Números ordenados: {a}, {b}"
    else:
        return f"Números ordenados: {b}, {a}"


numeros = []

for i in range(1, 3):
    num = float(input(f"Ingrese el número {i}: "))
    numeros.append(num)

resultado = ordenar_numeros(numeros[0], numeros[1])

print(resultado)