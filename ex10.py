print("-"*20)
print("  Orçamento mensal")
print("-"*20)

orcamento = float(input("Digite o orçamento máximo: R$ "))

total_gasto = 0

while total_gasto <= orcamento:
    gasto = float(input("Digite um gasto (negativo para sair): R$ "))

    if gasto < 0:
        break

    total_gasto += gasto

    if total_gasto > orcamento:
        print("Orçamento excedido!")
        break

sobrou = orcamento - total_gasto

print("\nResumo:")
print(f"Total gasto: R$ {total_gasto:.2f}")
print(f"Saldo restante: R$ {sobrou:.2f}")