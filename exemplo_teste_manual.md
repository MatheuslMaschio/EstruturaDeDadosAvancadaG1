# 🧪 EXEMPLO PARA TESTE MANUAL

## 📋 Cenário de Teste
Vamos simular um restaurante fast food com 5 grupos diferentes para testar a priorização.

## 🚀 Passos para Teste Manual

### 1️⃣ **Iniciar o Sistema**
```bash
python fast_food_system.py
```

### 2️⃣ **Definir Tamanho da Fila**
- Escolha opção **1**
- Digite: `5` (para permitir 5 grupos na fila)

### 3️⃣ **Adicionar Grupos (Opção 2)**
Adicione os seguintes grupos nesta ordem:

**Grupo 1:**
- Nome: `Família Grande`
- Pessoas: `6`
- Tempo: `25`

**Grupo 2:**
- Nome: `Cliente Individual`
- Pessoas: `1`
- Tempo: `12`

**Grupo 3:**
- Nome: `Casal Silva`
- Pessoas: `2`
- Tempo: `18`

**Grupo 4:**
- Nome: `Casal Santos`
- Pessoas: `2`
- Tempo: `10`

**Grupo 5:**
- Nome: `Grupo de Amigos`
- Pessoas: `4`
- Tempo: `20`

### 4️⃣ **Verificar Priorização (Opção 3)**
- Escolha opção **3** para ver o próximo grupo
- **Resultado esperado**: `Cliente Individual` (1 pessoa)

### 5️⃣ **Ver Status das Filas (Opção 7)**
- Escolha opção **7**
- **Resultado esperado**: Ordem de prioridade:
  1. Cliente Individual (1 pessoa, 12 min)
  2. Casal Santos (2 pessoas, 10 min)
  3. Casal Silva (2 pessoas, 18 min)
  4. Grupo de Amigos (4 pessoas, 20 min)
  5. Família Grande (6 pessoas, 25 min)

### 6️⃣ **Preparar Refeições (Opção 4)**
Execute a opção **4** três vezes:

**Primeira vez:**
- **Resultado esperado**: Cliente Individual
- Tempo de espera: 12 minutos

**Segunda vez:**
- **Resultado esperado**: Casal Santos
- Tempo de espera: 22 minutos (10 + 12)

**Terceira vez:**
- **Resultado esperado**: Casal Silva
- Tempo de espera: 40 minutos (18 + 12 + 10)

### 7️⃣ **Verificar Status Após Preparo (Opção 7)**
- **Fila de prioridades**: 2 grupos restantes
- **Fila de preparo**: 3 grupos em preparo

### 8️⃣ **Entregar Refeições (Opção 5)**
Execute a opção **5** duas vezes:

**Primeira entrega:**
- **Resultado esperado**: Cliente Individual
- Mensagem: "Refeição pronta para o grupo 'Cliente Individual'!"

**Segunda entrega:**
- **Resultado esperado**: Casal Santos
- Mensagem: "Refeição pronta para o grupo 'Casal Santos'!"

### 9️⃣ **Testar Simulação (Opção 6)**
- Escolha opção **6**
- Digite: `8` (para gerar 8 grupos aleatórios)
- Observe como os grupos são automaticamente ordenados por prioridade

## 🎯 **O que Observar**

### ✅ **Priorização Correta:**
- Grupos menores sempre aparecem primeiro
- Em caso de empate (mesmo número de pessoas), menor tempo de preparo vem primeiro

### ✅ **Cálculo de Tempo:**
- Tempo de espera = tempo do próprio grupo + soma dos tempos na fila de preparo
- O tempo é atualizado dinamicamente conforme refeições são entregues

### ✅ **Funcionamento das Filas:**
- **Fila 1 (Prioridades)**: MIN HEAP - sempre retorna o menor
- **Fila 2 (Preparo)**: FIFO - primeiro a entrar, primeiro a sair

## 🚨 **Teste de Validação**

### Teste de Fila Lotada:
1. Defina fila com tamanho 3
2. Adicione 4 grupos
3. **Resultado esperado**: Erro na 4ª tentativa

### Teste de Dados Inválidos:
1. Tente adicionar grupo com 0 pessoas
2. **Resultado esperado**: Erro de validação

## 📊 **Resultado Final Esperado**

Após todos os testes, você deve ter observado:
- ✅ Priorização correta por número de pessoas
- ✅ Desempate por tempo de preparo
- ✅ Cálculo correto de tempos de espera
- ✅ Funcionamento correto das duas filas
- ✅ Validações de entrada funcionando
- ✅ Simulação gerando dados realistas

## 💡 **Dica**
Use a opção **7** (Mostrar status) frequentemente para acompanhar como as filas mudam durante o processo!
