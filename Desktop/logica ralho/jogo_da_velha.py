import random
def mostrar_tabuleiro(tabuleiro):
    print ("\n")
    print (f"{tabuleiro[0]} | {tabuleiro[1]} | {tabuleiro[2]} ")
    print ("---+---+---+")
    print (f"{tabuleiro[3]} | {tabuleiro[4]} | {tabuleiro[5]} ")
    print ("---+---+---+")
    print (f"{tabuleiro[6]} | {tabuleiro[7]} | {tabuleiro[8]}")
    print ("\n")

def vitoria (tabuleiro, jogador):
    combinacoes_vitoria = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], #linhas
        [0, 3, 6], [1, 4, 7], [2, 5, 8], #colunas
        [0, 4, 8], [2, 4, 6]             #diagnais
    ]

    for combo in combinacoes_vitoria:
        if all (tabuleiro[i] == jogador for i in combo):
            return True
    return False

def jogo_da_velha():
    tabuleiro = [" " for _ in range(9)]
    jogador_atual = "X"

    for rodada in range(9):
        mostrar_tabuleiro(tabuleiro)
        while True:
            try:
                posicao = int(input(f"qual posição de (1-9) você escolhe?: ")) - 1
                if posicao < 0 or posicao > 8:
                    print("Posição indisponível! escolha de 1-9.")
                elif tabuleiro[posicao] != " ":
                    print ("Essa posição não está disponível! Escolha outra.")
                else:
                    break
            except ValueError:
                print("Por favor, digite u número válido.")
            
        tabuleiro[posicao] = jogador_atual

        if vitoria(tabuleiro, jogador_atual):
            mostrar_tabuleiro(tabuleiro)
            print(f"Parabéns, jogador {jogador_atual} venceu!!!")
            return
        
        jogador_atual = "O" if jogador_atual == "X" else "X"

    
    mostrar_tabuleiro(tabuleiro)
    print("Empate!!!")

if __name__ == "__main__":
    jogo_da_velha()
     