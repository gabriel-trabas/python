qtd = 0
soma = 0
media = 0

# Entrada inicial de valores
valor = float(input("Informe o valor (ou 0 para sair): "))

while valor > 0.0:
    soma = soma + valor 
    qtd = qtd + 1
    # IMPORTANTE: Esta linha precisa estar DENTRO do while para pedir o próximo número
    valor = float(input("Informe o valor (ou 0 para sair): "))

# Cálculo da média com proteção para não dividir por zero
if qtd > 0:
    media = soma / qtd
    print("\n Total da soma: ", soma)
    print(" Quantidade de valores digitados: ", qtd)
    print(" Média dos valores: ", media)
else:
    print("\n Nenhum valor positivo foi inserido.")

