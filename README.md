# Atividade Avaliativa — 2VA

Este repositório contém as soluções em Python desenvolvidas para a Atividade Avaliativa da 2ª Verificação de Aprendizagem (2VA) da disciplina de Técnicas de Programação. As questões aplicam conceitos fundamentais de estruturas lineares (Pilhas e Filas) e algoritmos de ordenação (Bubble Sort).

## Equipe

- Henrique de Oliveira Melo
- Paulo Vieira da Silva Júnior
- Davi Antônio Silva Oliveira

## Questões

### Questão 1 - Pilha de Alarmes

Um painel de controle elétrico registra os últimos alarmes disparados em uma subestação. Por
razões de segurança, o técnico precisa sempre verificar e desligar o alarme mais recente
primeiro (o último a entrar é o primeiro a sair).

Você recebeu a seguinte sequência de alarmes (em ordem de chegada):

```c
"Sobretensão fase A"
"Falha no disjuntor 3"
"Temperatura elevada no transformador"
```

Implemente em Python uma pilha usando lista para:

- A. Inserir os três alarmes acima.
- B. Exibir o alarme do topo sem removê-lo.
- C. Remover e exibir os alarmes um a um, na ordem correta de atendimento

### Código Implementado Q1

![Code Image](assets/questao-1.png)

### Questão 2 - Fila de Atendimento

Uma concessionária de energia elétrica atende solicitações de reparo na ordem em que
chegam. As seguintes solicitações foram registradas:

```c
Cliente 1: "Sem energia no bairro Farol"
Cliente 2: "Poste com fio caído na Av. Fernandes Lima"
Cliente 3: "Medidor com leitura errada"
```

Implemente em Python uma fila usando lista para:

- A. Inserir as três solicitações na ordem acima.
- B. Processar as solicitações na ordem correta de atendimento.
- C. Ao final, verificar se a fila está vazia e exibir uma mensagem.

### Código Implementado Q2

![Code Image](assets/questao-2.png)

### Questão 3 - Bubble Sort

Um sistema de monitoramento registra as tensões em Volts medidas em cinco pontos de uma
rede elétrica ao longo do dia:

```c
tensoes = [220, 127, 380, 110, 250]
```

O engenheiro responsável precisa analisar essas leituras em ordem crescente para identificar
os pontos de menor tensão primeiro.

Implemente o Bubble Sort para ordenar a lista de tensões em ordem crescente sem usar `sort()` ou `sorted()`. Exiba a lista antes e depois da ordenação.

### Código Implementado Q3

![Code Image](assets/questao-3.png)
