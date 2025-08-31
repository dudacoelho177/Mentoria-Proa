# Entrada
numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

# Processamento
if numero2 != 0:
    resultado = numero1 / numero2
    # Saída
    print(f"A divisão de {numero1} / {numero2} é: {resultado}")
else:
    print("Erro: Divisão por zero não permitida.")
