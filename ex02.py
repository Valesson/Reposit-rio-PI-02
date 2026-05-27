n = int(input("Digite um número inteiro positivo: "))

x = 0
y = 1

while y <= n:
    x += y
    y += 1
    
print("A soma é: ", x)