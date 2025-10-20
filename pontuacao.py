def carregar_pontuacoes():
    pontuacoes = []
    try:
        with open("pontuacoes.txt", "r") as arquivo:
            for linha in arquivo:
                nome, pontos = linha.strip().split(":")
                pontuacoes.append((nome, int(pontos)))
    except FileNotFoundError:
        # Caso o arquivo ainda não exista, retorna lista vazia
        pass

    return pontuacoes

def salvar_ranking(nome, pontos):
    pontuacoes = carregar_pontuacoes()
    pontuacoes.append((nome, pontos))
    pontuacoes.sort(key=lambda x: x[1], reverse=True)  # ordena do maior pro menor

    with open("pontuacoes.txt", "w") as arquivo:
        for n, p in pontuacoes:
            arquivo.write(f"{n}:{p}\n")
