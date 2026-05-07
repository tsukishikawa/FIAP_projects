for i in range(1, total + 1):
    data_valida = False
 
    while data_valida == False:
        print("Digite a data de entrega do livro", i, "(formato DD/MM/AAAA):")
        data = input()
 
        partes = data.split("/")
 
        if len(partes) == 3 and len(partes[0]) == 2 and len(partes[1]) == 2 and len(partes[2]) == 4:
            print("Data do livro", i, "registrada:", data)
            data_valida = True
        else:
            print("Data inválida! Use o formato DD/MM/AAAA.")