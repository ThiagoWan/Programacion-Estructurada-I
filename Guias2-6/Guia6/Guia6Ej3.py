def tipo_triangulo(l1, l2, l3):
    if l1 == l2 == l3:
        return "Triángulo equilátero"
    elif l1 == l2 or l1 == l3 or l2 == l3:
        return "Triángulo isósceles"
    else:
        return "Triángulo escaleno"


lados = []

for i in range(1, 4):
    lado = float(input(f"Ingrese el lado {i}: "))
    lados.append(lado)

resultado = tipo_triangulo(lados[0], lados[1], lados[2])

print(resultado)