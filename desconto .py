while True: 
    valor = float(input("Digite o vavlor de compra:"))
    if valor >=1000:
     desconto = 0.20
    elif valor >= 500:
     desconto = 0.10
    elif valor >= 100:
      desconto =0.05
    else:
      desconto =0
    valor_final = valor -(valor * desconto)
    print(f"desconto aplicado : {desconto *100:.0f}%")
    print(f" Valor final : R$ {valor_final:.2f}")
    continuar = input("Deseja calculr outro valor? (s/n): ")
    if continuar .lower()!= "s":
        break