# exercicio 5 - Contador de Palavras

# Função separar palavras de frase em lista
def separa_palavras(frase):
    palavras = []                                
    palavra_actual = ""
    for carac in frase:
        if carac == " ":                             # <---- trata dos espaços vazios entre palavras
            if palavra_actual:
                palavras.append(palavra_actual) 
            palavra_actual = ""
        else:
            palavra_actual += carac
    if palavra_actual:
        palavras.append(palavra_actual)
    return palavras

# função principal
def main():
    frase = input("\nEscreva uma frase: ")

    lista_palavras = separa_palavras(frase)

    num_palavras = len(lista_palavras)

    if lista_palavras:
        palavra_longa = max(lista_palavras, key=len)
    else:
        palavra_longa = ""



    print(f"\nA sua frase tem {num_palavras} palavras.")
    print(f"A palavra mais longa é '{palavra_longa}'.\n")


main()