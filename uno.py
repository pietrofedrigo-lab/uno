import random
import time
import sys

# Definição das cartas
CORES = ['Vermelho', 'Verde', 'Azul', 'Amarelo']
VALORES = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

class Carta:
    def __init__(self, cor, valor):
        self.cor = cor
        self.valor = valor

    def __str__(self):
        return f"{self.valor} {self.cor}"

    def pode_ser_jogada_sobre(self, outra_carta):
        # A carta pode ser jogada se tiver a mesma cor ou o mesmo valor da carta no topo
        return self.cor == outra_carta.cor or self.valor == outra_carta.valor

def criar_baralho():
    baralho = []
    for cor in CORES:
        baralho.append(Carta(cor, '0'))
        for valor in VALORES[1:]:
            baralho.append(Carta(cor, valor))
            baralho.append(Carta(cor, valor))
    random.shuffle(baralho)
    return baralho

def mostrar_mao(jogador_nome, mao):
    print(f"\n--- Mão de {jogador_nome} ---")
    for i, carta in enumerate(mao):
        print(f"[{i}] - {carta}")
    print(f"[{len(mao)}] - Comprar uma carta")

def jogar_uno():
    print("=== BEM-VINDO AO UNO (Versão Simplificada) ===")
    
    try:
        # Pede o número de jogadores e garante que é um número válido (2 a 4)
        while True:
            try:
                num_jogadores = int(input("Quantos jogadores? (2-4): "))
                if 2 <= num_jogadores <= 4:
                    break
                else:
                    print("Por favor, escolha entre 2 a 4 jogadores.")
            except ValueError:
                print("Por favor, digite apenas números inteiros.")
        
        jogadores = {f"Jogador {i+1}": [] for i in range(num_jogadores)}
        
        baralho = criar_baralho()
        pilha_descarte = []

        # Distribui 7 cartas para cada jogador
        for nome in jogadores:
            for _ in range(7):
                jogadores[nome].append(baralho.pop())

        primeira_carta = baralho.pop()
        pilha_descarte.append(primeira_carta)

        turno_atual = 0
        nomes_jogadores = list(jogadores.keys())
        sentido_jogo = 1

        jogo_rolando = True

        while jogo_rolando:
            jogador_atual = nomes_jogadores[turno_atual]
            mao_atual = jogadores[jogador_atual]
            carta_topo = pilha_descarte[-1]

            print("\n" + "="*40)
            print(f"CARTA NO TOPO: >>> {carta_topo} <<<")
            print("="*40)
            
            mostrar_mao(jogador_atual, mao_atual)
            
            jogada_valida = False
            while not jogada_valida:
                try:
                    escolha = int(input("\nEscolha o número da carta para jogar ou compre: "))
                    
                    if escolha == len(mao_atual):
                        # Comprar carta
                        if len(baralho) == 0:
                            topo = pilha_descarte.pop()
                            baralho = pilha_descarte[:]
                            random.shuffle(baralho)
                            pilha_descarte = [topo]
                            print("Baralho reembaralhado!")
                        
                        nova_carta = baralho.pop()
                        mao_atual.append(nova_carta)
                        print(f"{jogador_atual} comprou uma carta: {nova_carta}")
                        jogada_valida = True
                    
                    elif 0 <= escolha < len(mao_atual):
                        carta_escolhida = mao_atual[escolha]
                        
                        if carta_escolhida.pode_ser_jogada_sobre(carta_topo):
                            pilha_descarte.append(mao_atual.pop(escolha))
                            print(f"{jogador_atual} jogou {carta_escolhida}!")
                            jogada_valida = True
                            
                            if len(mao_atual) == 0:
                                print(f"\n🎉🎉🎉 {jogador_atual} VENCEU O JOGO! 🎉🎉🎉")
                                jogo_rolando = False
                                break
                            elif len(mao_atual) == 1:
                                print(f"⚠️ {jogador_atual} gritou: UNO!!! ⚠️")
                        else:
                            print("Jogada inválida! A cor ou o número devem ser iguais à carta do topo.")
                    else:
                        print("Número inválido. Tente novamente.")
                except ValueError:
                    print("Por favor, digite um número válido.")

            if not jogo_rolando:
                break

            time.sleep(1.5)
            turno_atual = (turno_atual + sentido_jogo) % num_jogadores

    # Esta exceção captura o atalho "Ctrl + C" para fechar o programa sem mostrar um erro feio
    except KeyboardInterrupt:
        print("\n\nJogo interrompido. Até à próxima!")
        sys.exit()

if __name__ == "__main__":
    jogar_uno()