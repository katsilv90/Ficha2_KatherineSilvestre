# exercicio 11 - Playlist Musical

import random

playlist = ["Música 1", "Música 2", "Música 3", "Música 4", "Música 5", "Música 6"]


# função menu
def menu():
    print("\n*** Menu ***\n")
    print("1 - Adicionar música")
    print("2 - Remover música")
    print("3 - Misturar playlist")
    print("4 - Mostrar primeira música")
    print("5 - Mostrar playlist")
    print("6 - Sair")

#função mostrar playlist
def show_play():
    print("\nPlaylist atual:")
    if not playlist:
        print("A playlist está vazia.")
    else:       
        for musica in playlist:
            print(f"{musica}")

#função adcicionar músicas à lista
def add_musica(musica):
    playlist.append(musica)
    print(f"'{musica}' adicionada!")

# função remover músicas da lista
def remove_musica(musica):
    if musica in playlist:
        playlist.remove(musica)
        print(f"'{musica}' removida!")
    else:
        print(f"'{musica}' não encontrada na playlist.")

#função misturar músicas na lista
def mix_playlist():
    if len(playlist) >= 2:               # <---- Para garantir que tenha pelo menos 2 músicas para tentar misturar
        meio = len(playlist) // 2        # divide ao meio
        parte1 = playlist[:meio]         # [:x] cria nova lista do início até ao meio
        parte2 = playlist[meio:]         # [x:] cria nova lista do meio até ao fim
        random.shuffle(parte1)
        random.shuffle(parte2)
        playlist[:] = parte2 + parte1
        print("Playlist misturada!")
    else:
        print("Músicas insuficientes para misturar.")

# função para mostrar música que está a tocar no momento
def play_first():
    if playlist:
        print(f"\nNow Playing: {playlist[0]}")
    else:
        print("A playlist está vazia.")

# função loop principal
def main():
    while True:
        menu()
        try:
            escolha = int(input("Escolha: "))
        except ValueError:
            print("Por favor, digite um número válido.")
            continue

        if escolha == 1:
            musica = input("Adicionar: ").title()
            add_musica(musica)
        elif escolha == 2:
            musica = input("Remover: ").title()
            remove_musica(musica)
        elif escolha == 3:
            mix_playlist()
        elif escolha == 4:
            play_first()
        elif escolha == 5:
            show_play()
        elif escolha == 6:
            print("Encerrou programa.")
            break
        else:
            print("Opção inválida.")



main()