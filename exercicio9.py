# exercicio 9 - Histórico de Temperaturas

# fuhnção input de tempraturas
def ler_temp():
    temperaturas = []
    print("Digite as temperaturas dos 7 dias da semana:")
    for dias_sem in range(1, 8):
        while True:
            try:
                temp = float(input(f"Dia {dias_sem}: "))
                temperaturas.append(temp)
                break
            except ValueError:
                print("Por favor, digite um número válido.")
    return temperaturas

# função para calcular média
def media(temperaturas):
    soma = 0
    for temp in temperaturas:
        soma += temp
    return soma / len(temperaturas)

# Função para encontrar dia mais quente
def mais_quente(temperaturas):
    maior_temp = temperaturas[0]
    dia = 1
    for dias_sem in range(len(temperaturas)):
        if temperaturas[dias_sem] > maior_temp:
            maior_temp = temperaturas[dias_sem]
            dia = dias_sem + 1
    return dia, maior_temp

# função para encontrar dia mais frio
def mais_frio(temperaturas):
    menor_temp = temperaturas[0]
    dia = 1
    for dias_sem in range(len(temperaturas)):
        if temperaturas[dias_sem] < menor_temp:
            menor_temp = temperaturas[dias_sem]
            dia = dias_sem + 1
    return dia, menor_temp

# função para encontrar dias acima de 20º
def acima_20(temperaturas):
    contador = 0
    for temp in temperaturas:
        if temp > 20:
            contador += 1
    return contador


# função principal
def main():
    temperaturas = ler_temp()
    medias = media(temperaturas)
    dia_quente, temp_quente = mais_quente(temperaturas)
    dia_frio, temp_frio = mais_frio(temperaturas)
    dias_acima_20 = acima_20(temperaturas)

    # resultados
    print("\n*** Histórico de Temperaturas ***")
    print(f"Temperatura média: {medias:.2f}°C")
    print(f"Dia mais quente: Dia {dia_quente} ({temp_quente}°C)")
    print(f"Dia mais frio: Dia {dia_frio} ({temp_frio}°C)")
    print(f"Dias acima de 20°C: {dias_acima_20} dias.\n")


main()