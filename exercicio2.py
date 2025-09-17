# exercicio 2 - Notas de Alunos

print("\n*** Média de Alunos ***\n")

notas = {}                                                                                       # dicionario para guardar nomes e notas de alunos

#inicio do loop
while True:                                                                                      # loop para inserir vários alunos

    nome = str(input("\nInsere nome do aluno/a: ")).title()                                       # .title formata input para maiuscula
    if nome not in notas:                                                                         # se nome de aluno não estiver no dicionário, adiciona com uma lista vazia
        notas[nome] = []
    
    while True:                                                                                   # loop para adicionar mais do que uma nota ao mesmo aluno
        nota = int(input(f"\nInsere nota do aluno/a {nome}: "))
        notas[nome].append(nota)
        
        repetir = str(input(f"\nQuer adicionar mais notas ao aluno/a {nome}? S/N? ")).upper()     
        if repetir == "N":
            break                                                                                 # quebra loop se não quizer adicionar mais notas ao mesmo aluno
    seguinte = str(input("\nDeseja inserir notas para outro aluno/a? (S/N): ")).upper()           # se responder S volta ao input do novo nome de seguinte aluno
    if seguinte == "N":
        break                                                                                     

#função para saber média
def media():                                                                                      
    medias = {}                                                                                   # guarda médias de cada aluno
    for aluno, total_notas in notas.items():                                                      # percorre cada aluno e notas no dicionário notas{}
        media_aluno = sum(total_notas) // len(total_notas)                                        # cálculo de fazer média
        medias[aluno] = media_aluno                                                               # guarda a média no novo dicionário medias{}
        print(f"{aluno}: Média = {media_aluno}")
    return medias

# função para saber maior média
def maior(medias):                                                                               # encontra maior média do dicionário médias{}
    aluno_maior = max(medias, key=medias.get)                                                    # encontra nome do aluno com a média mais alta -> função get vai buscar nome + média desse nome no dicionário medias{}              
    media_maior = medias[aluno_maior]
    print(f"O aluno/a {aluno_maior} tem a média maior de {media_maior} valores.")

# função para saber menor média
def menor(medias):                                                                                # encontra menor média do dicionário médias{}
    aluno_menor = min(medias, key=medias.get)
    media_menor = medias[aluno_menor]
    print(f"O aluno/a {aluno_menor} tem a média menor de {media_menor} valores.")

print("*** Média dos Alunos ***")
medias = media()                                                                                  # chama a função media e guarda o resultado

print("\n*** Médias maior e menor ***")                                                           # mostra o aluno com maior ou menos média
maior(medias)
menor(medias)

print("\n*** Resultado final ***")                                                                # mostra quem passou e cumbou
for aluno, notas_medias in medias.items():                                                        # percorre o dicionário medias{} e compara a média de cada aluno se for maior ou menor que 10
    if notas_medias >= 10:
        print(f"{aluno} passou de ano.")
    else:
        print(f"{aluno} chumbou.")