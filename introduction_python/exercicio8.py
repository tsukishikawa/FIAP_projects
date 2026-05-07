contador = 1
menor = None

while contador <= 10:
    numero = float(input("Digite um número: "))
    
    if contador == 1:
        menor = numero
    else:
        if numero < menor:
            menor = numero
    
    contador = contador + 1

print("O menor número digitado foi:", menor)