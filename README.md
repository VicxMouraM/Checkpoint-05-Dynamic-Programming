# Dynamic Programming — Checkpoint

## Integrantes do Grupo
| Integrante       | RA      |
|------------------|---------|
| Victoria Moura   | RM555474|
| Renato Luiz      | RM556403|

---

## 1. Introdução

O problema da **Troca de Moedas (Coin Change)** consiste em determinar **a menor quantidade de moedas** capaz de formar exatamente um montante **M**, assumindo que:
- As moedas possuem **valores inteiros positivos**; e
- Há **quantidade ilimitada** de cada moeda.

Esse é um **problema de otimização**, pois buscamos **minimizar** o número total de moedas usadas.

### Programação Dinâmica (PD)
A **PD** aplica-se quando um problema apresenta:
- **Subestrutura ótima**: a solução ótima do problema maior é composta por soluções ótimas de subproblemas menores;
- **Subproblemas sobrepostos**: os mesmos subproblemas aparecem repetidamente, favorecendo **memoização** ou **tabelas**.

O Coin Change é um caso clássico de PD.

---

## 2. Abordagens Implementadas

Foram implementadas quatro versões com diferentes características de desempenho:

1. **Estratégia Gulosa (Iterativa)** — escolhe sempre a maior moeda possível que não ultrapasse o restante. É simples, mas **não garante** solução ótima em todos os conjuntos de moedas.  
   **Exemplo de falha:** para `M = 6` e `moedas = [1,3,4]`, o guloso pega `4+1+1` (3 moedas), porém o ótimo é `3+3` (2 moedas).

2. **Recursiva Pura (Ingênua)** — explora todas as combinações sem cache; é didática, porém **exponencial** e inviável para `M` grande.

3. **Recursiva com Memoização (Top-Down)** — armazena resultados de subproblemas, eliminando recomputações. Mantém clareza recursiva, mas com **tempo** `O(M·k)` e **espaço** `O(M)`.

4. **Programação Dinâmica (Bottom-Up)** — preenche iterativamente uma tabela `dp` onde `dp[i]` é a menor quantidade de moedas para somar `i`. É estável, previsível e eficiente: **tempo** `O(M·k)` e **espaço** `O(M)`.

> `k` = número de tipos de moedas; `M` = montante alvo.

---

## 3. Análise de Complexidade (O/Ω/Θ)

| Abordagem                   | Tipo       | Tempo (O/Ω/Θ)                    | Espaço |
|----------------------------|------------|----------------------------------|--------|
| Estratégia Gulosa          | Iterativa  | O(k log k) · Ω(k) · Θ(k log k)*  | O(1)   |
| Recursiva Pura             | Recursiva  | Exponencial (≈ O(k^M))           | O(M)   |
| Recursiva + Memoização     | Top-Down   | O(M·k) · Ω(M·k) · Θ(M·k)         | O(M)   |
| Programação Dinâmica       | Bottom-Up  | O(M·k) · Ω(M·k) · Θ(M·k)         | O(M)   |

*Se as moedas já chegarem ordenadas, o custo pode ser Θ(k).*

---

## 4. Conclusão

- A **estratégia gulosa** é rápida e simples, mas **pode falhar** para certos conjuntos de moedas.  
- A **recursiva pura** revela a estrutura do problema, porém tem custo **exponencial**.  
- **Memoização (Top-Down)** e **PD (Bottom-Up)** entregam soluções **ótimas** com custo `O(M·k)`.  
- Entre elas, o **Bottom-Up** costuma ser preferido por evitar sobrecarga de chamadas recursivas e por ser determinístico em memória/tempo.

---

## 5. Como Executar

### Requisitos
- Python 3.10+

### Execução
```bash
python coin_change.py
```

### Uso como módulo
```python
from coin_change import *
print(qtdeMoedas(6, [1,3,4]))        # Gulosa (pode falhar)
print(qtdeMoedasRec(6, [1,3,4]))     # Recursiva pura
print(qtdeMoedasRecMemo(6, [1,3,4])) # Recursiva com memoização (Top-Down)
print(qtdeMoedasPD(6, [1,3,4]))      # PD Bottom-Up
```

---

## 6. Observações de Implementação
- Validação de entradas com mensagens claras de erro.
- Retorno de `-1` quando M não puder ser formado.
- Casos de teste incluem cenários possíveis, impossíveis e `M=0`.

---

## 7. Integrantes 
- **Victoria Moura (RM555474)**
- **Renato Luiz (RM556403)**