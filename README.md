# 🍔 Sistema de Atendimento Fast Food

## 📋 Descrição
Sistema implementado para a matéria de Estrutura de Dados Avançada que simula o atendimento de um fast food utilizando **Fila com Prioridades (MIN HEAP)** e **Fila FIFO**.

## 🎯 Objetivo
Otimizar o atendimento priorizando grupos menores e tempos de preparo menores para maximizar a rotatividade de clientes.

## 🏗️ Estruturas Utilizadas

### 1. Fila com Prioridades (MIN HEAP)
- **Implementação**: `heapq` do Python
- **Propósito**: Armazenar pedidos aguardando preparo
- **Critério de prioridade**: 
  1. Menor quantidade de pessoas
  2. Menor tempo de preparo (em caso de empate)

### 2. Fila FIFO
- **Implementação**: Lista Python com `append()` e `pop(0)`
- **Propósito**: Armazenar pedidos em preparo
- **Comportamento**: Primeiro a entrar, primeiro a sair

## 📊 Estrutura dos Dados
Cada item é representado por uma tupla:
```python
(quantidade_pessoas: int, tempo_preparo: int, nome_grupo: str)
```

## 🚀 Como Executar

### Execução Interativa
```bash
python fast_food_system.py
```

### Teste Automatizado
```bash
python teste_sistema.py
```

## 📱 Menu de Opções

1. **Definir tamanho da fila com prioridades**
   - Define o limite máximo de grupos na fila de prioridades

2. **Adicionar novo grupo na fila com prioridades**
   - Adiciona um grupo com validações de entrada
   - Mostra erro se a fila estiver lotada

3. **Mostrar próximo grupo aguardando**
   - Exibe informações do próximo grupo sem removê-lo

4. **Preparar próxima refeição**
   - Move o próximo grupo da fila de prioridades para a fila de preparo
   - Calcula tempo estimado de espera

5. **Entregar refeição**
   - Remove o primeiro pedido da fila de preparo
   - Confirma entrega da refeição

6. **Gerar simulação**
   - Cria grupos aleatórios para teste
   - Permite interação com dados pré-definidos

7. **Mostrar status das filas**
   - Exibe estado atual de ambas as filas

## 🧪 Exemplo de Uso

```python
# Criar sistema
sistema = FastFoodSystem()

# Definir tamanho da fila
sistema.definir_tamanho_fila(5)

# Adicionar grupos
sistema.adicionar_grupo(2, 15, "Casal Silva")
sistema.adicionar_grupo(1, 10, "Cliente Individual")
sistema.adicionar_grupo(4, 20, "Família Santos")

# Preparar refeições
sistema.preparar_proxima_refeicao()  # Cliente Individual (prioridade)
sistema.preparar_proxima_refeicao()  # Casal Silva

# Entregar refeição
sistema.entregar_refeicao()  # Cliente Individual
```

## 🔍 Características Técnicas

- **MIN HEAP**: Prioriza grupos menores automaticamente
- **Ordenação por tupla**: Python compara tuplas elemento por elemento
- **Validações**: Entrada de dados e limites de fila
- **Interface amigável**: Menu interativo com emojis e formatação
- **Simulação**: Geração automática de dados para teste

## 📈 Vantagens do Sistema

1. **Eficiência**: MIN HEAP garante O(log n) para inserção e remoção
2. **Justiça**: Grupos menores são atendidos primeiro
3. **Flexibilidade**: Sistema permite diferentes tamanhos de fila
4. **Rastreabilidade**: Acompanhamento completo do status das filas
5. **Simulação**: Teste fácil com dados aleatórios

## 🎓 Conceitos de Estrutura de Dados Aplicados

- **Heap Binário**: Estrutura de árvore completa
- **Fila de Prioridades**: Ordenação automática por prioridade
- **Fila FIFO**: Processamento sequencial
- **Operações de Heap**: `heappush()`, `heappop()`
- **Comparação de Tuplas**: Ordenação lexicográfica

## 📝 Observações

- O sistema prioriza grupos menores para maximizar rotatividade
- Em caso de empate no número de pessoas, prioriza menor tempo de preparo
- O tempo de espera é calculado considerando todos os pedidos em preparo
- Interface em português conforme solicitado
