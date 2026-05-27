n = int(input("Digite um número inteiro (0 para parar): "))
soma = 0
while not n == 0:
    soma += n
    n = int(input("Digite um número inteiro: "))
print("A soma  de todos os números digitados é", soma)