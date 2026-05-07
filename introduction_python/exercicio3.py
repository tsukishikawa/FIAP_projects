contador = 1
menores = 0

while contador <= 15:
    idade = int(input("Digite a idade da pessoa: "))
    
    if idade < 18:
        menores = menores + 1
    
    contador = contador + 1

print("Quantidade de pessoas com menos de 18 anos:", menores)