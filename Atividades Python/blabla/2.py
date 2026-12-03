def somar_gastos(valores):
    soma = 0
    soma = sum(num)
    if soma <= 200:
        print ('Dentro do orçamento')
    elif soma > 200:
        print ('Acima do orçamento')
    return soma
num = [20,50,90,10]
print(somar_gastos([num]))
 
 
    