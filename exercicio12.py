# exercicio 12 - Registo de Exercícios

# função exercicio da semana
def exer_semana():
    dias = ["2ª-Feira", "3ª-Feira", "4ª-Feira", "5ª-Feira", "6ª-Feira", "Sábado", "Domingo"]
    min_dia = []     # <---- lista vazia para guardar input minutos

    for dia in dias:
        while True:       #loop para evitar erros/ repete até ter input válido
            try:
                min = float(input(f"Quantos minutos de exercício na {dia}? "))
                if min < 0:
                    print("Digite um número positivo.")               
                else:
                    min_dia.append(min)
                    break
            except ValueError:
                print("Por favor digite um número.")

    total_min = sum(min_dia)
    max_min = max(min_dia)
    dia_max = dias[min_dia.index(max_min)]

    # Verifica se fez exercício todos os dias
    todos_dias = True
    for min in min_dia:
        if min == 0:
            todos_dias = False
            break

    print(f"\nTotal de minutos de exercício na semana: {total_min: .2f}")
    print(f"Dia com mais exercício: {dia_max} fez {max_min: .2f} minutos")
    if todos_dias:
        print("Fez exercício todos os dias da semana!")
    else:
        print("Não fez exercício em todos os dias da semana.")

exer_semana()