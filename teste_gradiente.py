import random
import importlib.util

spec = importlib.util.spec_from_file_location("grad", "gradiente.py")
grad = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grad)


def sequencia_aleatoria(L):
    seq = []
    cont = 0
    while cont < L:
        seq.append(float(random.choice([0, 1])))
        cont += 1
    return seq


def com_ruido(sequencia, intensidade):
    nova = []
    for valor in sequencia:
        nova.append(valor + random.uniform(-intensidade, intensidade))
    return nova


def testar(nome, N, gerar_inicio, gerar_alvo, eta, lam):
    acertos = 0
    soma_passos = 0
    n = 0
    while n < N:
        inicio = gerar_inicio()
        alvo = gerar_alvo()
        tr = grad.descer(inicio, alvo, eta, lam, 2000, 0.000001)
        final = grad.binarizar_sequencia(tr[len(tr) - 1])

        alvo_int = []
        for valor in alvo:
            alvo_int.append(int(valor))

        if final == alvo_int:
            acertos += 1
        soma_passos = soma_passos + len(tr) - 1
        n += 1

    print(f"{nome:28s} | eta = {eta:4} | lambda = {lam:3} | acertos: {acertos}/{N} | passos medios: {soma_passos / N:.1f}")


if __name__ == "__main__":
    random.seed(11)
    L = 23
    N = 30

    oficial = []
    for valor in grad.seq_inicial_oficial:
        oficial.append(float(valor))

    zeros = []
    for valor in grad.seq_alvo_oficial:
        zeros.append(float(valor))

    print("\nINICIO E ALVO ALEATORIOS")
    etas = [0.05, 0.25, 0.5, 0.75]
    i = 0
    while i < len(etas):
        testar("aleatorio -> aleatorio", N, lambda: sequencia_aleatoria(L), lambda: sequencia_aleatoria(L), etas[i], 0)
        i += 1

    print("\nSEQUENCIA OFICIAL COM RUIDO NOS VALORES")
    ruidos = [0.1, 0.3, 0.45]
    i = 0
    while i < len(ruidos):
        r = ruidos[i]
        testar(f"oficial + ruido {r}", N, lambda: com_ruido(oficial, r), lambda: zeros, 0.25, 0)
        i += 1

    print("\nCOM O CUSTO (eta = 0.05)")
    lambdas = [0.1, 0.2, 0.3]
    i = 0
    while i < len(lambdas):
        testar("aleatorio -> aleatorio", N, lambda: sequencia_aleatoria(L), lambda: sequencia_aleatoria(L), 0.05, lambdas[i])
        i += 1
