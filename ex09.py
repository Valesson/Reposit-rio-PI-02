print("-"*10)
print("   MENU")
print("-"*10)

n = 0

while not(n == 3):
    print("Digite: \n")
    n = int(input("1. Somar dois números \n2. Subtrair dois números \n3. Sair \n"))
    
    if n == 1:
        soma1 = float(input("Digite um número: "))
        soma2 = float(input("Digite outro número: "))
        somaTotal = soma1 + soma2
        print(f"A soma dos dois números é: {somaTotal}")
    elif n == 2:
        sub1 = float(input("Digite um número: "))
        sub2 = float(input("Digite outro número: "))
        subTotal = sub1 - sub2
        print(f"A subtração de {sub1} com {sub2} é igual à: {subTotal}")
    elif n == 3:
        print("Obrigado! <3")
    else:
        print("Erro")