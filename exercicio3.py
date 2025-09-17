# exericio 3 - Jogo de adivinha

import random

num_aleatorio = random.choice(range(1,11))          # <---- escolhe número aleatório entre 1 e 10

# função jogo
def jogo_adivinha():
    tentativas = 0
    chances = 5                                      # limite de tentativas
    while tentativas != num_aleatorio:               # repete enquanto as tentativas forem diferentes do numero escolhido
        try:
            tentativas = int(input("Escolha um número de 1 a 10: "))
            chances -= 1
            if chances >= 0:
                try:
                    if tentativas < 1 or tentativas > 10:                         # <--- palpite têm que ser ente 1 e 10
                        print("Por favor digite um número inteiro de 0 a 10.")
                    elif tentativas < num_aleatorio:                                       
                        print(f"Muito baixo!!! Tem mais {chances} tentativas.")
                    elif tentativas > num_aleatorio:
                        print(f"Muito alto!!! Tem mais {chances} tentativas.")
                    else:
                        print(f"Parabéns! ACERTOU! Sobrou {chances} tentativas!")
                except ValueError:
                    print("Por favor digite um número inteiro de 0 a 10.")                
            else:
                print("Acabou as chances! Você perdeu!")             
                print(f"O número correcto era {num_aleatorio}.")                
        except ValueError:
            print("Por favor digite um número inteiro de 0 a 10.")
    

print("Jogo de Adivinha")
print("Tem 5 tentativas para adivinhar!")
jogo_adivinha()