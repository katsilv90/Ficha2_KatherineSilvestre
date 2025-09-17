# exercicio 7 - Inventário Simples


stock = []    # <---- lista de sotck vazio


# função menu
def menu():
        print("\n*** Menu Invertário ***\n")
        print("1. Adicionar produto")
        print("2. Vender produto")
        print("3. Verificar disponibilidade")
        print("4. Listar stock")


# função para adicionar produtos
def add_produto(produto):
    if produto in stock:
        print(f"O produto {produto} já está no stock.")
    else:
        stock.append(produto)
        print(f"Produto {produto} adicionado ao stock.")

# função para remover produtos
def remove_produto(produto):
    if produto in stock:
        stock.remove(produto)
        print(f"Produto {produto} removido do stock.")
    else:
        print(f"O produto {produto} não está no stock.")

# função para verificar disponibilidade
def disponibilidade(produto):
    if produto in stock:
        print(f"O produto {produto} está  em stock.")
    else:
        print(f"O produto {produto} não está em stock.")


# função para ver stock
def lista_stock():
    if stock:
        print("Produtos em stock:")
        for prod in stock:
            print(f"{prod}")
    else:
        print("Stock está vazio.")

# função principal -----> loop do programa
def main():
    while True:
        menu()
        
        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            print("Escolha inválida. Digite um número.")
            continue

        if escolha == 1:
            produto = input("Adicionar: ")
            add_produto(produto)
        elif escolha == 2:
            produto = input("Vender: ")
            remove_produto(produto)
        elif escolha == 3:
            produto = input("Verificar: ")
            disponibilidade(produto)
        elif escolha == 4:
            lista_stock()
        elif escolha == 5:
            print("Encerrou o programa.")
            break
        else:
            print("Opção inválida. Tente novamente.")


main()