import matplotlib.pyplot as plt

def calcular_probabilidades(contagens):
    pesos = {letra: 1/(c+1) for letra, c in contagens.items()}                      # cada letra (A, B, C, D, E) terá um peso, o qual é difinido pelo inverso de 1 + quantas vezes você assianlou ela
    soma = sum(pesos.values())                                                      # soma dos pesos
    return {letra: pesos[letra]/soma for letra in pesos}                            # retorna a razão entre o peso da letra e o peso total


def total_respostas(contagens):
    return sum(contagens.values())                                                  # conta o todos de questões realizadas


def main():
    contagens = {}

    print("Digite quantas vezes você já marcou cada alternativa:\n")
    for letra in ["A", "B", "C", "D", "E"]:
        contagens[letra] = int(input(f"{letra}: "))                                # pergunta em cadeia a quantia de vezes que você marcou tal alternativa(letra) até que todas tenham sido varridas(A, B, C, D, E)

    letras = list(contagens.keys())

    plt.ion()

    fig, ax1 = plt.subplots()

    valores = list(contagens.values())
    barras = ax1.bar(letras, valores)                                             # define que o eixo x representará cada letra

    ax1.set_ylabel("Quantidade")                                                  # define que o eixo y representará a quantidade
    ax1.set_ylim(0, 45)
    ax1.axhline(y=9, linestyle='--')

    ax2 = ax1.twinx()                                                             # o eixo x do gráfico sobreposto representarão a mesma coisa(letras)
    probs = calcular_probabilidades(contagens)                                    # calcula a probabilidade de cada letra dentro da função main, para por no gráfico
    linha, = ax2.plot(letras, list(probs.values()), marker='o')

    ax2.set_ylabel("Probabilidade")                                               # define que o eixo y representará a probabilidade
    ax2.set_ylim(0, 1)                                                            # como estamos falando de probabilidade, obviamente o limite mínimo e máximo serão, resepectivamente, 0 e 1

    ax1.set_title("Contagem + Probabilidade (Tempo Real)")                        # define o título do gráfico gerado pela sobreposição dos dois gráficos

    plt.show()                                                                    # mostra o gráfico

    while total_respostas(contagens) < 45:                                        # enquanto o total de respostas for menor que 45 essa lógica ficará em loop
        probs = calcular_probabilidades(contagens)

        print("\nProbabilidades (maior → menor):")                                # mostra as probabilidades de ser cada alternativa
        ordenado = sorted(probs.items(), key=lambda x: x[1], reverse=True)        # define que a ordem como as probabilidades serão entregues será base em qual é maor/menor
        for l, p in ordenado:
            print(f"{l}: {p*100:.2f}%")                                           # ao invés de mostra 0.probabilidade, ele da ela em forma de porcentagem

        escolha = input("Resposta (A/B/C/D/E): ").upper()                         # independemente de o usuário der uma resposta em maísculo ou minúsculo ele irá interpretar como maísculo, para que possa calcular a probabilidade

        if escolha in contagens:
            contagens[escolha] += 1

            for barra, v in zip(barras, contagens.values()):
                barra.set_height(v)

            nova_probs = calcular_probabilidades(contagens)                       # define uma nova probabilidade com base na alternativa escolhida
            linha.set_ydata(list(nova_probs.values()))

            plt.draw()                                                            # modifica o gráfico a depender da resposta
            plt.pause(0.1)

        else:
            print("Entrada inválida!")                                            # se a responda dada em "escolha", após ser posta em caps lock, não pertencer ao conjunto de possíveis alternativas(A, B, C, D, E) o programa fala que está inválido

        print(f"Total: {total_respostas(contagens)}/45")                          # faz uma relação entre quantidade de respostas e a quantidade de questões

    plt.ioff()
    plt.show()

if __name__ == "__main__":
    main()