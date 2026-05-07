num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

while num1 == num2:
    print("Os números não podem ser iguais. Digite novamente.")
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))

if num1 > num2:
    diferenca = num1 - num2
else:
    diferenca = num2 - num1

print("A diferença entre o maior e o menor número é:", diferenca)