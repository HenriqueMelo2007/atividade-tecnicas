# ============================================================
# Atividade Avaliativa 2VA
# Discentes: Henrique de Oliveira Melo, Paulo Vieira da Silva Júnior, Davi Antônio Silva Oliveira
# ============================================================


# ============================================================
# QUESTÃO 1 — PILHA DE ALARMES
# ============================================================

# Uma pilha é uma estrutura de dados do tipo LIFO (Last In, First Out),
# ou seja, o último elemento inserido é o primeiro a ser removido.
# Em Python, listas nativas suportam esse comportamento com append() para
# inserir no topo (push) e pop() para remover e retornar o topo (pop).
# A ordem LIFO garante que o alarme mais recente — possivelmente o mais crítico
# — seja atendido antes dos anteriores, conforme a lógica de segurança da subestação.

# Inicializa a pilha como lista vazia
pilha = []

# a) Insere os três alarmes na pilha — append() adiciona ao final (topo da pilha)
pilha.append("Sobretensão fase A")                    # posição 0 (base)
pilha.append("Falha no disjuntor 3")                  # posição 1 (meio)
pilha.append("Temperatura elevada no transformador")  # posição 2 (topo)

# b) Exibe o alarme do topo sem removê-lo — índice -1 acessa o último elemento
print("Alarme no topo:", pilha[-1])

# c) Remove e exibe os alarmes um a um
while pilha:                        # enquanto a pilha não estiver vazia
    print("Atendendo:", pilha.pop())  # remove do topo

# Exibe mensagem indicando que a pilha está vazia
if not pilha:
    print("Pilha vazia.")


# ============================================================
# QUESTÃO 2 — FILA DE ATENDIMENTO
# ============================================================

# Uma fila é uma estrutura de dados do tipo FIFO (First In, First Out),
# ou seja, o primeiro elemento inserido é o primeiro a ser removido.
# Em Python, listas simulam esse comportamento com append() para inserir
# no final (enqueue) e pop(0) para remover o primeiro elemento (dequeue).
# A ordem FIFO garante que as solicitações sejam atendidas na sequência
# de chegada, respeitando a prioridade de quem aguarda há mais tempo.

# Inicializa a fila como lista vazia
fila = []

# a) Insere as solicitações na ordem de chegada (enqueue)
fila.append("Sem energia no bairro Farol")
fila.append("Poste com fio caído na Av. Fernandes Lima")
fila.append("Medidor com leitura errada")

# b) Processa e remove as solicitações na ordem correta
while fila:                           # enquanto a fila não estiver vazia
    print("Atendendo:", fila.pop(0))  # remove e retorna o primeiro elemento

# c) Verifica se a fila está vazia e exibe mensagem final
if not fila:
    print("Fila vazia. Todas as solicitações foram atendidas.")


# ============================================================
# QUESTÃO 3 — BUBBLE SORT
# ============================================================

# Papel do laço externo — for i in range(n - 1):
#   Controla quantas passagens serão realizadas. Com n=5 elementos, são necessárias
#   no máximo n-1 = 4 passagens para garantir a ordenação completa.
#   A variável i também indica quantos elementos do final já estão em posição correta.
#
# Papel do laço interno — for j in range(n - 1 - i):
#   Percorre os pares adjacentes (tensoes[j] e tensoes[j+1]) ainda não fixados.
#   O limite n-1-i evita recomparar os i últimos elementos, que já foram
#   corretamente posicionados pelas passagens anteriores — otimizando o algoritmo.
#
# O que ocorre em cada passagem (com tensoes = [220, 127, 380, 110, 250]):
#   Passagem i=0: compara 4 pares → 380 (maior) migra para a última posição
#                 [220,127,380,110,250]→[127,220,380,110,250]→[127,220,110,380,250]→[127,220,110,250,380]
#   Passagem i=1: compara 3 pares → 250 se posiciona corretamente
#                 [127,220,110,250,380]→[127,110,220,250,380]
#   Passagem i=2: compara 2 pares → 127 e 110 trocam
#                 [127,110,220,250,380]→[110,127,220,250,380]
#   Passagem i=3: compara 1 par → 110 < 127, sem troca; lista já ordenada
#
# Como os maiores elementos migram para o final:
#   A cada passagem, o maior elemento ainda desordenado é "empurrado" para a direita
#   através de trocas consecutivas entre vizinhos, até alcançar sua posição definitiva.

tensoes = [220, 127, 380, 110, 250]
print('Lista original: ', tensoes)

# Implementação do Bubble Sort abaixo:
n = len(tensoes)

for i in range(n - 1):              # n-1 passagens são suficientes para ordenar
    for j in range(n - 1 - i):      # ignora os i últimos elementos (já ordenados)
        if tensoes[j] > tensoes[j + 1]:                              # compara vizinhos
            tensoes[j], tensoes[j + 1] = tensoes[j + 1], tensoes[j] # troca se necessário

print('Lista ordenada: ', tensoes)