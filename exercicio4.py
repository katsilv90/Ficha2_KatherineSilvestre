# exercicio 4 - Organizador de filmes

filmes = []   # <--- Lista vazia

# main menu
def menu():
    print("\n *** Menu MyFilmList ***\n")
    print("1 - Ver lista")
    print("2 - Adicionar Filmes")
    print("3 - Ordenar por alfabeto")
    print("4 - Pesquisar Filme")

# print lista de filmes
def ver_lista():   
        if len(filmes) == 0:
            print(f"Lista encontra-se vazia.")
        else:
            for filme in filmes:
                print(f"{filme}")

# adicionar filmes à lista vazia
def add_filme():
    new_filme = input("Add Movie: ").title()
    filmes.append(new_filme)
    print(f"Adicionou {new_filme} à lista.")


# organizar por ordem alfabética lista de filmes
def sort_filme(filmes):
    ordena_filmes = len(filmes)
    for ord in range(ordena_filmes):
        for alfa in range(0, ordena_filmes - ord -1):            # 0 é o valor inicial de alfa        -1 garante que não ultrapassa o último índice ao comparar filmes[alfa] com filmes[alfa+1]
            if filmes[alfa] > filmes[alfa + 1]: 
                filmes[alfa],filmes[alfa + 1] = filmes[alfa + 1], filmes[alfa]    # <----- Troca elementos   
    return filmes


# pesquisar filmes e se existem na lista
def find_filme():
    search_filme = input("Digite o filme que procura: ").title()
    encontrado = False
    for filme in filmes:
        if filme == search_filme:
            encontrado = True
            break
    if encontrado:
        print(f"{search_filme} encontra-se na lista.")
    else:
        print(f"{search_filme} não se encontra na lista.")


# função principal que faz as escolhas do main menu
def main():
    
    while True:

        menu()

        try:
            escolha = int(input("\nDigite uma opção: "))
            if escolha == 1:
                print("* Lista de Filmes *")
                ver_lista()
            elif escolha== 2:
                print("* Adicionar Filmes *")
                add_filme()
            elif escolha == 3:
                filmes_ordenados = sort_filme(filmes)
                print("* Filmes ordenados *")
                for filme in filmes_ordenados:
                    print(filme)
            elif escolha == 4:
                print("* Pesquisar Filmes *")
                find_filme()
        except ValueError:
            print("Por favor, digite uma opção de 1 a 4. ")



main()