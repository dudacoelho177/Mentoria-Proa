import math

lado = float(input("Digite o valor do lado do hexágono: "))

area = (3 * math.sqrt(3) * lado**2) / 2

print(f"A área do hexágono com lado {lado} é: {area}")
