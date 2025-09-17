# exercicio 10 - Menu Restaurante

# Lista de pratos disponíveis no menu
menu = ["Espargete à Bolonhesa","Frango Grelhado","Salmão Grelhado","Pizza","Arroz de Marisco","Lasanha"]

# Lista para guardar os pedidos
pedidos = []

# Preço fixo por prato
preco_prato = 10.0

# Função para mostrar ementa
def mostrar_menu():
    print("\n*** MENU ***\n")
    num = 1
    for prato in menu:
        print(str(num) + " - " + prato + f" - {preco_prato:.2f}€")     # <---- para adicionar por exemplo 1. automático à lista
        num += 1
    print("0 - Finalizar o pedido.\n")

# Função para adicionar pratos à lista pedidos
def pratos():
    while True:
        try:
            escolha = int(input("Escolha um prato: "))
            if escolha == 0:
                break
            elif 1 <= escolha <= len(menu):
                prato_escolhido = menu[escolha - 1]
                pedidos.append(prato_escolhido)
                print(f"'{prato_escolhido}' adicionado ao pedido.")
            else:
                print("Número inválido. Tente novamente.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

# Função conta final/ recibo
def pedido():
    print("\n* Pedido *")
    for prato in pedidos:
        print(f"- {prato}")
    total = len(pedidos) * preco_prato
    print(f"\nTotal a pagar: {total:.2f}€\n")

# Execução do programa
def main():
    mostrar_menu()
    pratos()
    pedido()

main()