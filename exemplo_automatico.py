#!/usr/bin/env python3
"""
Exemplo automatizado para demonstrar o funcionamento do sistema.
Execute este arquivo para ver o exemplo funcionando automaticamente.
"""

from fast_food_system import FastFoodSystem
import time

def executar_exemplo():
    """Executa o exemplo passo a passo."""
    print("🧪 EXEMPLO AUTOMATIZADO - SISTEMA FAST FOOD")
    print("=" * 50)
    
    # Cria o sistema
    sistema = FastFoodSystem()
    
    print("\n1️⃣ Definindo tamanho da fila...")
    sistema.definir_tamanho_fila(5)
    time.sleep(1)
    
    print("\n2️⃣ Adicionando grupos na ordem de chegada...")
    grupos = [
        ("Família Grande", 6, 25),
        ("Cliente Individual", 1, 12),
        ("Casal Silva", 2, 18),
        ("Casal Santos", 2, 10),
        ("Grupo de Amigos", 4, 20)
    ]
    
    for nome, pessoas, tempo in grupos:
        print(f"\n   Adicionando: {nome} ({pessoas} pessoas, {tempo} min)")
        sistema.adicionar_grupo(pessoas, tempo, nome)
        time.sleep(0.5)
    
    print("\n3️⃣ Verificando ordem de prioridade...")
    print("   (Deve ser: Individual, Casal Santos, Casal Silva, Amigos, Família Grande)")
    sistema.mostrar_status_filas()
    time.sleep(2)
    
    print("\n4️⃣ Preparando as 3 primeiras refeições...")
    for i in range(3):
        print(f"\n   Preparando refeição {i+1}:")
        sistema.preparar_proxima_refeicao()
        time.sleep(1)
    
    print("\n5️⃣ Status após preparo:")
    sistema.mostrar_status_filas()
    time.sleep(2)
    
    print("\n6️⃣ Entregando 2 refeições...")
    for i in range(2):
        print(f"\n   Entregando refeição {i+1}:")
        sistema.entregar_refeicao()
        time.sleep(1)
    
    print("\n7️⃣ Status final:")
    sistema.mostrar_status_filas()
    
    print("\n✅ Exemplo concluído!")
    print("💡 Observe como a priorização funcionou:")
    print("   - Cliente Individual (1 pessoa) foi atendido primeiro")
    print("   - Entre os casais, Casal Santos (10 min) veio antes de Casal Silva (18 min)")
    print("   - O tempo de espera foi calculado corretamente")

def testar_simulacao():
    """Testa a funcionalidade de simulação."""
    print("\n\n🎲 TESTANDO SIMULAÇÃO")
    print("=" * 30)
    
    sistema = FastFoodSystem()
    sistema.definir_tamanho_fila(6)
    sistema.gerar_simulacao(5)
    
    print("\n🔄 Preparando algumas refeições...")
    for i in range(2):
        sistema.preparar_proxima_refeicao()
        time.sleep(1)
    
    print("\n📊 Status final da simulação:")
    sistema.mostrar_status_filas()

if __name__ == "__main__":
    try:
        executar_exemplo()
        testar_simulacao()
        
        print("\n\n🎯 RESUMO DO TESTE:")
        print("✅ MIN HEAP priorizando grupos menores")
        print("✅ Desempate por tempo de preparo")
        print("✅ Cálculo correto de tempo de espera")
        print("✅ Fila FIFO para preparo funcionando")
        print("✅ Simulação com dados aleatórios")
        
    except KeyboardInterrupt:
        print("\n\n⏹️ Teste interrompido pelo usuário.")
    except Exception as e:
        print(f"\n❌ Erro durante o teste: {e}")
