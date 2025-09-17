# exercicio 6 - Simulador de fila

# main menu
def menu():
    print("\n*** Fila de Banco ***")
    print("1. Adicionar pessoa à fila")
    print("2. Chamar próxima pessoa")
    print("3. Mostrar quantidade de pessoas na fila")
    print("4. Mostrar quem é o próximo")


# função principal
def main():

    fila =[]
    contador_senha = 0
    atendimento_proximo = 0


    while True:
        menu()
        
        escolha = int(input("Escolha uma opção: "))

        if escolha == 1:
            contador_senha +=1
            senha = contador_senha
            fila.append(senha)
            print(f"A senha {senha} foi adicionada à fila.")

        elif escolha == 2:
            if atendimento_proximo < len(fila):
                print(f"Próxima senha é {atendimento_proximo}")
                atendimento_proximo += 1
            else:
                print("Fila está vazia.")
        
        elif escolha == 3:
            faltam = len(fila) - atendimento_proximo
            print(f"Faltam atender {faltam} pessoas.")

        elif escolha == 4:
            if atendimento_proximo < len(fila):
                print(f"Próxima senha é {fila[atendimento_proximo]}")
            else:
                print("Fila está vazia.")



main()