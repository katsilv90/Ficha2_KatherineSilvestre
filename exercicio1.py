# exercicio 1 - Lista de Compras

print("\n*** MY SHOPPING LIST ***")

lista_total =[]                                                          # lista para guardar input para fazer print de lista total na escolha 2
lista_falta = []                                                         # lista para guardar input para fazer print de lista total na escolha 4
                                                                         # o input na escolha 1 guarda nas 2 listas

inicio = True
# inicio do loop
while inicio: 
    print("\nEscolha a opção de (1-4): ")
    print("1 - Adicionar intens.")
    print("2 - Mostrar todos os itens.")
    print("3 - Itens comprados (remover).")
    print("4 - O que falta comprar.")
    print("5 - Fechar programa.")
    escolha = input("Escolha: ")

    if escolha == "1":
        while True:                                                        # loop utilizado para repetir pergunta de confirmação
            print("\n*** ADICIONAR ITENS ***")
            itens= input("--> ")
            lista_total.append(itens)                                      # adiciona items à lista para mostrar na escolha 2
            lista_falta.append(itens)                                      # adiciona items à lista para mostrar na escolha 4
            confirm = input("Quer adicionar mais items? (S/N?) ").upper()            
            if confirm == "N":                
                break

    elif escolha =="2":     
        print("\n*** MOSTRAR ITENS ***")
        for item in lista_total:
            print(f"{item}")

    elif escolha == "3":
        while True:                                                          # loop utilizado para repetir pergunta de confirmação
            print("\n*** REMOVER ITENS ***")
            itens= input("--> ")
            if itens in lista_falta:
                lista_falta.remove(itens)                                     # remove items à lista
                print(f"{itens} foi comprado.")
            else:
                print(f"{itens} não se encontra na lista.")                                           
            confirm = input("Quer remover mais items? (S/N?) ").upper()
            if confirm == "N":
                break

    elif escolha == "4":
        print("\n*** ITENS QUE FALTAM COMPRAR ***")
        for item in lista_falta:
            print(f"{item}")

    elif escolha == "5":
        print("\n*** ENCERROU PROGRAMA ***\n.")
        inicio = False

    else:
        print("Opção inválida! Escolha opção entre 1 e 5.")