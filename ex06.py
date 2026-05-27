horas = int(input("Digite quantas horas serão registradas: "))

contador = 0
producaoTotal = 0

while contador < horas:
    producao = int(input("Digite a quantidade de peças produzidas: "))
    
    producaoTotal += producao
    contador += 1

producaoMedia = producaoTotal / horas

print("Produção total:", producaoTotal)
print("Produção média por hora:", producaoMedia)