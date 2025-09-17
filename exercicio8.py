# exercicio 8 - Gerador de equipas

import random

jogadores = ["João","Ana","Miguel","Pedro","Francisco","Rita","Manuel","Rui","Tomás","Simone","Maria","Martim"]


random.shuffle(jogadores)      # <----- mistura aleatória


equipaA = []
equipaB = []

# divive jogadores em duas equipas
for player in range(len(jogadores)):
    if player % 2 == 0:
        equipaA.append(jogadores[player])
    else:
        equipaB.append(jogadores[player])

# função para mostrar lista das equipas
def equipas():
    print("\nEquipa A:")
    for a in equipaA:
        print(a)
    print("\nEquipa B:")
    for b in equipaB:
        print(b)

# função para trocar membros de esquipa
def switch():
    print("\n*** Trocar Jogadores ***")
    jogadorA = input("Nome do jogador da Equipa A a trocar: ").title()
    jogadorB = input("Nome do jogador da Equipa B a trocar: ").title()
    
    if jogadorA in equipaA and jogadorB in equipaB:
        equipaA.remove(jogadorA)
        equipaA.append(jogadorB)
        equipaB.remove(jogadorB)        
        equipaB.append(jogadorA)
        print(f"\nJogador da Equipa A {jogadorA} e da Equipa B {jogadorB} trocados com sucesso!")
        equipas()
    else:
        print("\nJogadores inválidos. Tente novamente.")

# função loop principal
def main():
    while True:
        equipas()
        
        try:
            escolha = int(input("\n1 - Trocar jogadores de equipa: \n2 - Sair\nEscolha: "))
            if escolha == 1:
                switch()                
            elif escolha == 2:
                print("\nPrograma encerrou.\n")
                break
            else:
                    print("\nEscolha inválida. Escolha opção 1 ou 2\n")
        except ValueError:
            print("\nPor favor escolha opção 1 ou 2.\n")


main()