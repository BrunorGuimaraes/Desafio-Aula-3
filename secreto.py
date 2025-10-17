"""
Desafio - Número Secreto

O programa escolhe um número secreto fixo.
O jogador deve tentar adivinhar esse número, digitando sua tentativa no console.
"""

numero_secreto = 4


palpite = int(input("Tente adivinhar o número de 1 a 10: "))

if palpite == numero_secreto:
    print("Parabéns, você acertou o número secreto!")
elif palpite < numero_secreto:
    print(f"Errou! O número secreto é maior que {palpite}.")
else:
    print(f"Errou! O número secreto é menor que {palpite}.")

