#!/usr/bin/env python3
"""
Script de teste para demonstrar o funcionamento do sistema de fast food.
Este script simula o uso do sistema sem interação manual.
"""

from fast_food_system import FastFoodSystem

def demonstrar_sistema():
    """Demonstra o funcionamento completo do sistema."""
    print("🧪 DEMONSTRAÇÃO DO SISTEMA DE FAST FOOD")
    print("="*50)
    
    # Cria o sistema
    sistema = FastFoodSystem()
    
    # 1. Define o tamanho da fila
    print("\n1️⃣ Definindo tamanho da fila...")
    sistema.definir_tamanho_fila(5)
    
    # 2. Adiciona alguns grupos manualmente
    print("\n2️⃣ Adicionando grupos manualmente...")
    sistema.adicionar_grupo(2, 15, "Casal Silva")
    sistema.adicionar_grupo(4, 20, "Família Santos")
    sistema.adicionar_grupo(1, 10, "Cliente Individual")
    sistema.adicionar_grupo(3, 18, "Grupo de Amigos")
    
    # 3. Mostra o próximo grupo
    print("\n3️⃣ Mostrando próximo grupo...")
    sistema.mostrar_proximo_grupo()
    
    # 4. Mostra status das filas
    print("\n4️⃣ Status das filas:")
    sistema.mostrar_status_filas()
    
    # 5. Prepara algumas refeições
    print("\n5️⃣ Preparando refeições...")
    sistema.preparar_proxima_refeicao()
    sistema.preparar_proxima_refeicao()
    
    # 6. Mostra status após preparo
    print("\n6️⃣ Status após preparo:")
    sistema.mostrar_status_filas()
    
    # 7. Entrega uma refeição
    print("\n7️⃣ Entregando refeição...")
    sistema.entregar_refeicao()
    
    # 8. Mostra status final
    print("\n8️⃣ Status final:")
    sistema.mostrar_status_filas()
    
    print("\n✅ Demonstração concluída!")
    print("💡 O sistema prioriza grupos menores (MIN HEAP)")
    print("💡 Grupos com mesmo número de pessoas são ordenados por tempo de preparo")

def testar_simulacao():
    """Testa a funcionalidade de simulação."""
    print("\n\n🎲 TESTANDO SIMULAÇÃO")
    print("="*30)
    
    sistema = FastFoodSystem()
    sistema.definir_tamanho_fila(8)
    sistema.gerar_simulacao(6)
    
    print("\n🔄 Preparando algumas refeições da simulação...")
    for i in range(3):
        sistema.preparar_proxima_refeicao()
    
    print("\n📊 Status após preparo:")
    sistema.mostrar_status_filas()

if __name__ == "__main__":
    demonstrar_sistema()
    testar_simulacao()
