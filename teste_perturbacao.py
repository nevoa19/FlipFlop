import random
import importlib.util

spec = importlib.util.spec_from_file_location("busca", "greedyBFS-flipflop.py")
busca = importlib.util.module_from_spec(spec)
spec.loader.exec_module(busca)


def perturbar(sequencia, quantidade):
    nova = []
    for bit in sequencia:
        nova.append(bit)

    trocados = []
    while len(trocados) < quantidade:
        posicao = random.randint(0, len(nova) - 1)
        if posicao not in trocados:
            trocados.append(posicao)
            if nova[posicao] == 1:
                nova[posicao] = 0
            else:
                nova[posicao] = 1
    return nova


def aplicar(sequencia, caminho):
    atual = sequencia
    i = 0
    while i < len(caminho):
        atual = busca.flip(atual, caminho[i][0], caminho[i][1])
        i += 1
    return atual


def testar_aleatorias(L, N):
    erros_greedy = 0
    erros_blocos = 0
    invalidos = 0

    par = 0
    while par < N:
        inicio = busca.gerar_sequencia(L)
        fim = busca.gerar_sequencia(L)
        d = busca.diferenca(inicio, fim)
        zeros = busca.sequencia_de_zeros(L)

        custo_bfs = 0
        if d != zeros:
            caminho_b, custo_bfs, exp, vis = busca.bfs_inteiros(d, L)
        caminho_g, custo_greedy = busca.greedy(d, zeros)
        caminho_k, custo_blocos = busca.guloso_blocos(inicio, fim)

        if custo_greedy != custo_bfs:
            erros_greedy += 1
        if custo_blocos != custo_bfs:
            erros_blocos += 1
        if aplicar(inicio, caminho_k) != fim:
            invalidos += 1

        par += 1

    print(f"L = {L:2d} | pares: {N} | greedy diferente da BFS: {erros_greedy} | blocos diferente da BFS: {erros_blocos} | solucoes invalidas: {invalidos}")


def testar_oficial_perturbada(N):
    zeros = busca.sequencia_de_zeros(len(busca.seq_inicial))
    quantidades = [1, 2, 3, 5]

    i = 0
    while i < len(quantidades):
        diferentes = 0
        invalidos = 0
        n = 0
        while n < N:
            seq = perturbar(busca.seq_inicial, quantidades[i])
            caminho_g, custo_greedy = busca.greedy(seq, zeros)
            caminho_k, custo_blocos = busca.guloso_blocos(seq, zeros)

            if custo_greedy != custo_blocos or custo_blocos != busca.heuristica(seq):
                diferentes += 1
            if aplicar(seq, caminho_g) != zeros or aplicar(seq, caminho_k) != zeros:
                invalidos += 1
            n += 1

        print(f"bits trocados: {quantidades[i]} | sequencias: {N} | custos diferentes: {diferentes} | solucoes invalidas: {invalidos}")
        i += 1


if __name__ == "__main__":
    random.seed(7)

    print("\nSEQUENCIAS ALEATORIAS COMPARADAS COM A BFS (otimo)")
    tamanhos = [4, 8, 10, 12, 14]
    i = 0
    while i < len(tamanhos):
        testar_aleatorias(tamanhos[i], 50)
        i += 1

    print("\nSEQUENCIA OFICIAL COM BITS TROCADOS (L = 23)")
    testar_oficial_perturbada(30)
