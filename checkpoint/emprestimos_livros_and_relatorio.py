# Empréstimo de livros e Relatorio teste
romance = 0
aventura = 0
historia = 0
 
while True:
    total = romance + aventura + historia
 
    if total >= 5:
        print("Máximo de 5 livros atingido!")
        break
 
    print("\n=== MENU DE LIVROS ===")
    print("1 - Romance")
    print("2 - Aventura")
    print("3 - História")
    print("4 - Encerrar empréstimos")
 
    opcao = input("Escolha uma opção: ")
 
    match opcao:
        case "1":
            romance += 1
            print("Livro de Romance emprestado!")
 
        case "2":
            aventura += 1
            print("Livro de Aventura emprestado!")
 
        case "3":
            historia += 1
            print("Livro de História emprestado!")
 
        case "4":
            print("Encerrando empréstimos...")
            break
 
        case _:
            print("Opção inválida!")
 
print("\n=== RESUMO DOS EMPRÉSTIMOS ===")

print(f"Usuário  : {nome}") 
print(f"Romance  : {romance}")
print(f"Aventura : {aventura}")
print(f"História : {historia}")
print(f"Total    : {romance + aventura + historia}")
 