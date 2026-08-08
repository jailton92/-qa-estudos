#calculadora
# Criando as funções

def somar(num1, num2):
    return num1 + num2


def subtrair(num1, num2):
    return num1 - num2




# Entrada dos números

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))



# Escolha da operação

operacao = input("Digite a operação (+ ou -): ")


# Decisão

if operacao == "+":
    resultado = somar(num1, num2)

elif operacao == "-":
    resultado = subtrair(num1, num2)

else:
    resultado = "Operação inválida"



# Saída

print(resultado) 
