soma = 0
contador = 1

while contador <= 5:
    temperatura = float(input(f"Digite a temperatura da praia {contador}: "))
    
    soma = soma + temperatura
    contador = contador + 1

media = soma / 5

print("A média das temperaturas é:", media, "°C")