import random
opcoes = ['pedra', 'papel', 'tesoura']
computador = random.choice(opcoes)
jogador = None
while jogador not in opcoes:
    jogador = input("Digite pedra, papel ou tesoura: ").lower()
    if jogador not in opcoes:
        print("Opção inválida. Tente novamente.")
if jogador == computador:
    print(f"Empate! Ambos escolheram {jogador}.")
elif (jogador == 'pedra' and computador == 'tesoura') or \
     (jogador == 'papel' and computador == 'pedra') or \
     (jogador == 'tesoura' and computador == 'papel'):
    print(f"Você venceu! {jogador} vence {computador}.")
else:
    print(f"Você perdeu! {computador} vence {jogador}.")