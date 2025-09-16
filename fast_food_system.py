import heapq
import random
import time
from typing import List, Tuple, Optional

class FastFoodSystem:
    """
    Sistema de atendimento de fast food com fila de prioridades e fila FIFO.
    Utiliza MIN HEAP para priorizar grupos menores e tempos de preparo menores.
    """
    
    def __init__(self):
        self.fila_prioridades: List[Tuple[int, int, str]] = []  # MIN HEAP
        self.fila_preparo: List[Tuple[int, int, str]] = []      # FIFO
        self.tamanho_maximo_fila = 0
        self.tempo_total_preparo = 0  # Soma dos tempos na fila de preparo
    
    def definir_tamanho_fila(self, tamanho: int) -> None:
        """Define o tamanho máximo da fila com prioridades."""
        if tamanho <= 0:
            print("❌ Erro: O tamanho da fila deve ser maior que zero!")
            return
        
        self.tamanho_maximo_fila = tamanho
        print(f"✅ Tamanho da fila com prioridades definido como: {tamanho}")
    
    def adicionar_grupo(self, quantidade_pessoas: int, tempo_preparo: int, nome_grupo: str) -> bool:
        """
        Adiciona um novo grupo na fila com prioridades.
        Retorna True se adicionado com sucesso, False caso contrário.
        """
        if len(self.fila_prioridades) >= self.tamanho_maximo_fila:
            print("❌ Erro: A fila com prioridades está lotada!")
            return False
        
        if quantidade_pessoas <= 0 or tempo_preparo <= 0:
            print("❌ Erro: Quantidade de pessoas e tempo de preparo devem ser maiores que zero!")
            return False
        
        # Adiciona na fila de prioridades (MIN HEAP)
        # heapq usa o primeiro elemento para ordenação, então usamos quantidade_pessoas
        heapq.heappush(self.fila_prioridades, (quantidade_pessoas, tempo_preparo, nome_grupo))
        print(f"✅ Grupo '{nome_grupo}' adicionado à fila com prioridades!")
        print(f"   📊 Pessoas: {quantidade_pessoas}, Tempo de preparo: {tempo_preparo} minutos")
        return True
    
    def mostrar_proximo_grupo(self) -> None:
        """Mostra o próximo grupo aguardando sem removê-lo da fila."""
        if not self.fila_prioridades:
            print("📭 A fila com prioridades está vazia!")
            return
        
        proximo = self.fila_prioridades[0]  # Primeiro elemento do heap
        quantidade, tempo, nome = proximo
        
        print("🔍 Próximo grupo aguardando:")
        print(f"   👥 Nome do grupo: {nome}")
        print(f"   👤 Quantidade de pessoas: {quantidade}")
        print(f"   ⏱️  Tempo de preparo: {tempo} minutos")
    
    def preparar_proxima_refeicao(self) -> None:
        """
        Remove o próximo grupo da fila de prioridades e o adiciona na fila de preparo.
        Calcula o tempo estimado de espera.
        """
        if not self.fila_prioridades:
            print("📭 Não há grupos aguardando na fila com prioridades!")
            return
        
        # Remove da fila de prioridades
        grupo = heapq.heappop(self.fila_prioridades)
        quantidade, tempo_preparo, nome = grupo
        
        # Calcula tempo de espera
        tempo_espera = tempo_preparo + self.tempo_total_preparo
        
        # Adiciona na fila de preparo (FIFO)
        self.fila_preparo.append(grupo)
        self.tempo_total_preparo += tempo_preparo
        
        print(f"🍳 Preparando refeição para o grupo '{nome}'!")
        print(f"   👤 Quantidade de pessoas: {quantidade}")
        print(f"   ⏱️  Tempo de preparo: {tempo_preparo} minutos")
        print(f"   ⏰ Tempo estimado de espera: {tempo_espera} minutos")
        print(f"   📋 Posição na fila de preparo: {len(self.fila_preparo)}")
    
    def entregar_refeicao(self) -> None:
        """Remove o primeiro pedido da fila de preparo e entrega a refeição."""
        if not self.fila_preparo:
            print("📭 Não há refeições em preparo!")
            return
        
        # Remove da fila de preparo (FIFO)
        grupo = self.fila_preparo.pop(0)
        quantidade, tempo_preparo, nome = grupo
        
        # Atualiza o tempo total de preparo
        self.tempo_total_preparo -= tempo_preparo
        
        print(f"🍽️  Refeição pronta para o grupo '{nome}'!")
        print(f"   👤 Quantidade de pessoas: {quantidade}")
        print(f"   ⏱️  Tempo de preparo: {tempo_preparo} minutos")
        print("   🎉 Pedido entregue com sucesso!")
    
    def mostrar_status_filas(self) -> None:
        """Mostra o status atual das duas filas."""
        print("\n📊 STATUS DAS FILAS:")
        print(f"   🔄 Fila com prioridades: {len(self.fila_prioridades)}/{self.tamanho_maximo_fila}")
        print(f"   🍳 Fila de preparo: {len(self.fila_preparo)} pedidos")
        print(f"   ⏱️  Tempo total de preparo restante: {self.tempo_total_preparo} minutos")
        
        if self.fila_prioridades:
            print("\n   📋 Próximos na fila com prioridades:")
            for i, (qtd, tempo, nome) in enumerate(self.fila_prioridades[:3], 1):
                print(f"      {i}. {nome} - {qtd} pessoas, {tempo} min")
        
        if self.fila_preparo:
            print("\n   🍳 Em preparo:")
            for i, (qtd, tempo, nome) in enumerate(self.fila_preparo, 1):
                print(f"      {i}. {nome} - {qtd} pessoas, {tempo} min")
    
    def gerar_simulacao(self, num_grupos: int = 10) -> None:
        """
        Gera uma simulação com grupos aleatórios.
        """
        if self.tamanho_maximo_fila == 0:
            print("❌ Erro: Defina primeiro o tamanho da fila com prioridades!")
            return
        
        # Limpa as filas para simulação
        self.fila_prioridades.clear()
        self.fila_preparo.clear()
        self.tempo_total_preparo = 0
        
        print(f"🎲 Gerando simulação com {num_grupos} grupos...")
        
        # Nomes de grupos possíveis
        nomes_grupos = [
            "Família Silva", "Casal Santos", "Amigos da Faculdade", "Grupo de Trabalho",
            "Família Oliveira", "Casal Costa", "Turma da Escola", "Equipe de Vendas",
            "Família Pereira", "Casal Lima", "Grupo de Viagem", "Time de Futebol",
            "Família Rodrigues", "Casal Alves", "Amigos do Bairro", "Grupo de Estudos"
        ]
        
        for i in range(num_grupos):
            # Gera dados aleatórios
            quantidade = random.randint(1, 8)  # 1 a 8 pessoas
            tempo_preparo = random.randint(5, 30)  # 5 a 30 minutos
            nome = random.choice(nomes_grupos) + f" #{i+1}"
            
            # Adiciona o grupo
            sucesso = self.adicionar_grupo(quantidade, tempo_preparo, nome)
            if not sucesso:
                print(f"⚠️  Fila lotada! Apenas {i} grupos foram adicionados.")
                break
        
        print(f"✅ Simulação concluída! {len(self.fila_prioridades)} grupos adicionados.")
        self.mostrar_status_filas()

def exibir_menu():
    """Exibe o menu principal do sistema."""
    print("\n" + "="*60)
    print("🍔 SISTEMA DE ATENDIMENTO FAST FOOD")
    print("="*60)
    print("1) Definir tamanho da fila com prioridades")
    print("2) Adicionar novo grupo na fila com prioridades")
    print("3) Mostrar próximo grupo aguardando")
    print("4) Preparar próxima refeição")
    print("5) Entregar refeição")
    print("6) Gerar simulação")
    print("7) Mostrar status das filas")
    print("0) Sair")
    print("="*60)

def main():
    """Função principal do programa."""
    sistema = FastFoodSystem()
    
    print("🍔 Bem-vindo ao Sistema de Atendimento Fast Food!")
    print("📋 Este sistema utiliza fila com prioridades (MIN HEAP) para otimizar o atendimento.")
    
    while True:
        exibir_menu()
        
        try:
            opcao = input("\n🔢 Digite sua opção: ").strip()
            
            if opcao == "0":
                print("👋 Obrigado por usar o sistema! Até logo!")
                break
            
            elif opcao == "1":
                tamanho = int(input("📏 Digite o tamanho da fila com prioridades: "))
                sistema.definir_tamanho_fila(tamanho)
            
            elif opcao == "2":
                if sistema.tamanho_maximo_fila == 0:
                    print("❌ Erro: Defina primeiro o tamanho da fila com prioridades!")
                    continue
                
                nome = input("👥 Digite o nome do grupo: ").strip()
                if not nome:
                    print("❌ Erro: Nome do grupo não pode estar vazio!")
                    continue
                
                try:
                    quantidade = int(input("👤 Digite a quantidade de pessoas: "))
                    tempo = int(input("⏱️  Digite o tempo de preparo (minutos): "))
                    sistema.adicionar_grupo(quantidade, tempo, nome)
                except ValueError:
                    print("❌ Erro: Quantidade e tempo devem ser números inteiros!")
            
            elif opcao == "3":
                sistema.mostrar_proximo_grupo()
            
            elif opcao == "4":
                sistema.preparar_proxima_refeicao()
            
            elif opcao == "5":
                sistema.entregar_refeicao()
            
            elif opcao == "6":
                try:
                    num_grupos = int(input("🎲 Digite o número de grupos para a simulação (padrão: 10): ") or "10")
                    sistema.gerar_simulacao(num_grupos)
                except ValueError:
                    print("❌ Erro: Número de grupos deve ser um número inteiro!")
            
            elif opcao == "7":
                sistema.mostrar_status_filas()
            
            else:
                print("❌ Opção inválida! Digite um número de 0 a 7.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrompido pelo usuário. Até logo!")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")
        
        input("\n⏸️  Pressione Enter para continuar...")

if __name__ == "__main__":
    main()
