
quantidade = int(input("Quantas peças foram vendidas? "))
faturamento = 0
for contador in range(1, quantidade + 1):
    valor = float(input(f"Digite o valor da peça {contador}: R$ "))
    faturamento = faturamento + valor
print("Faturamento do artesão:")
print(f"R$ {faturamento:.2f}")
