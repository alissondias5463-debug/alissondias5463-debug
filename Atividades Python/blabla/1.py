def contar_impares(num):
    contador = 0
    for numero in numeros:
        if numero % 2 != 0:
            contador += 1
    return contador

numeros = [1,2,4,5,6,7,8]
print(contar_impares ([numeros]))

