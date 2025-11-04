from __future__ import annotations

from functools import lru_cache
from math import inf
from typing import Iterable, List


def _validate_inputs(M: int, moedas: Iterable[int]) -> List[int]:
    """
    Valida os parâmetros de entrada e retorna a lista de moedas.
    
    Parâmetros:
        M (int): Montante alvo. Deve ser inteiro >= 0.
        moedas (Iterable[int]): Iterable de inteiros positivos (valores das moedas).
    
    Retorno:
        List[int]: Lista de moedas validada.
    
    Exceções:
        ValueError: Se M < 0 ou se existir moeda <= 0 ou não-inteira.
        TypeError: Se 'moedas' não for iterável.
    
    Complexidade:
        Tempo:  Θ(k) para varrer e checar as moedas.
        Espaço: Θ(k) para materializar a lista.
    """
    if not isinstance(M, int) or M < 0:
        raise ValueError("M deve ser um inteiro >= 0")
    try:
        moedas_list = list(moedas)
    except TypeError:
        raise TypeError("moedas deve ser iterável de inteiros positivos")
    if not moedas_list:
        return []
    if any((not isinstance(c, int)) or c <= 0 for c in moedas_list):
        raise ValueError("Todos os valores em 'moedas' devem ser inteiros positivos")
    return sorted(set(moedas_list))


def qtdeMoedas(M: int, moedas: Iterable[int]) -> int:
    """
    Estratégia Gulosa (Iterativa): escolhe sempre a maior moeda possível que
    não ultrapasse o restante do montante e repete até zerar ou não ser possível.
    
    Parâmetros:
        M (int): Montante alvo (M >= 0).
        moedas (Iterable[int]): Valores inteiros positivos; quantidade ilimitada.
    
    Retorno:
        int: menor número de moedas encontrado pelo guloso ou -1 se não fechou M.
             (Atenção: pode não ser ótimo para todos os conjuntos de moedas.)
    
    Complexidade:
        Tempo:  Θ(k log k) para ordenar + Θ(k) para uma passada => Θ(k log k).
                (Se já vierem ordenadas desc., Θ(k).)
        Espaço: Θ(1) além da lista ordenada.
    """
    moedas_list = _validate_inputs(M, moedas)
    if M == 0:
        return 0
    if not moedas_list:
        return -1

    moedas_list = sorted(moedas_list, reverse=True)
    restante = M
    usados = 0

    for c in moedas_list:
        if restante <= 0:
            break
        if c <= restante:
            qtd = restante // c
            usados += qtd
            restante -= qtd * c

    return usados if restante == 0 else -1


def qtdeMoedasRec(M: int, moedas: Iterable[int]) -> int:
    """
    Recursiva Pura (Ingênua): tenta todas as possibilidades sem cache.
    
    Parâmetros:
        M (int): Montante alvo (M >= 0).
        moedas (Iterable[int]): Valores inteiros positivos; quantidade ilimitada.
    
    Retorno:
        int: menor número de moedas, ou -1 se impossível formar M.
    
    Complexidade:
        Tempo:  Exponencial (≈ O(k^M)) devido à árvore de recursão com sobreposição.
        Espaço: Θ(M) pela profundidade máxima da recursão.
    """
    moedas_list = _validate_inputs(M, moedas)
    if M == 0:
        return 0
    if not moedas_list:
        return -1

    def rec(x: int) -> int:
        if x == 0:
            return 0
        if x < 0:
            return inf
        melhor = inf
        for c in moedas_list:
            r = rec(x - c)
            if r + 1 < melhor:
                melhor = r + 1
        return melhor

    ans = rec(M)
    return -1 if ans == inf else ans


def qtdeMoedasRecMemo(M: int, moedas: Iterable[int]) -> int:
    """
    Recursiva com Memoização (Top-Down): igual à recursiva pura, porém com cache.
    
    Parâmetros:
        M (int): Montante alvo (M >= 0).
        moedas (Iterable[int]): Valores inteiros positivos; quantidade ilimitada.
    
    Retorno:
        int: menor número de moedas, ou -1 se impossível formar M.
    
    Complexidade:
        Tempo:  Θ(M·k)  [O(M·k), Ω(M·k)], pois cada estado 0..M é computado uma vez.
        Espaço: Θ(M) pelo cache e, no pior caso, pela pilha de recursão.
    """
    moedas_list = _validate_inputs(M, moedas)
    if M == 0:
        return 0
    if not moedas_list:
        return -1

    @lru_cache(maxsize=None)
    def rec(x: int) -> int:
        if x == 0:
            return 0
        if x < 0:
            return inf
        melhor = inf
        for c in moedas_list:
            r = rec(x - c)
            if r + 1 < melhor:
                melhor = r + 1
        return melhor

    ans = rec(M)
    return -1 if ans == inf else ans


def qtdeMoedasPD(M: int, moedas: Iterable[int]) -> int:
    """
    Programação Dinâmica (Bottom-Up): preenche dp[i] = menor # de moedas para somar i.
    
    Parâmetros:
        M (int): Montante alvo (M >= 0).
        moedas (Iterable[int]): Valores inteiros positivos; quantidade ilimitada.
    
    Retorno:
        int: menor número de moedas, ou -1 se impossível formar M.
    
    Complexidade:
        Tempo:  Θ(M·k)  [O(M·k), Ω(M·k)].
        Espaço: Θ(M) para o vetor dp[0..M].
    """
    moedas_list = _validate_inputs(M, moedas)
    if M == 0:
        return 0
    if not moedas_list:
        return -1

    dp = [inf] * (M + 1)
    dp[0] = 0
    for i in range(1, M + 1):
        melhor = dp[i]
        for c in moedas_list:
            if c <= i and dp[i - c] + 1 < melhor:
                melhor = dp[i - c] + 1
        dp[i] = melhor
    return -1 if dp[M] == inf else dp[M]


if __name__ == '__main__':
    casos = [
        (6, [1, 3, 4]),          # guloso falha (ótimo = 2 com 3+3)
        (11, [1, 5, 6, 8]),
        (27, [10, 6, 1]),
        (7, [2, 4]),             # impossível -> -1
        (0, [2, 3]),             # 0 -> 0
    ]

    funs = [qtdeMoedas, qtdeMoedasRec, qtdeMoedasRecMemo, qtdeMoedasPD]

    for M, ms in casos:
        print(f"\nCaso M={M}, moedas={ms}")
        for f in funs:
            try:
                print(f"{f.__name__}: {f(M, ms)}")
            except Exception as e:
                print(f"{f.__name__}: erro -> {e}")