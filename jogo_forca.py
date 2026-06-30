import random

def start_game():
    SECRET_WORD = random.choice(["JAVA", "JAVASCRIPT", "PYTHON"])
    white_gaps = ["_"] * len(SECRET_WORD)

    return SECRET_WORD, white_gaps

def process_attempt(letter, SECRET_WORD, white_gaps, attempted_letters):
    attempted_letters.add(letter)

    if letter in SECRET_WORD:
        for i in range(len(SECRET_WORD)):
            if SECRET_WORD[i] == letter:
                white_gaps[i] = letter
        return True
    else:
        return False

# --- FLUXO PRINCIPAL DO JOGO ---
tentativas = 10
acertou = False
attempted_letters = set()

# Inicializa o jogo capturando o retorno da função
SECRET_WORD, white_gaps = start_game()

while not acertou and tentativas > 0:
    print("---JOGO DA FORCA---")
    print("--Tente adivinhar qual é a palavra ou selecione uma letra para ajudar a adivinhar--")
    print("="*30)
    print(f"Palavra: {' '.join(white_gaps)}")
    print("="*30)
    print(f"Tentativas restantes: {tentativas}")
    print(f"Letras já tentadas: {attempted_letters}")
    user_request = input("Selecione uma letra ou digite a palavra (ou 'SAIR' para desistir): ").upper()

    if user_request == "SAIR":
        print("Você solicitou sair, até a próxima *.*")
        break

# Validação para garantir que digitou algo válido
    if not user_request.isalpha():
        print("Por favor, digite apenas letras!")
        continue

# CENARIO 1 - Se o jogador tenta acerta a palavra inteira
    if len(user_request) > 1:
        if user_request == SECRET_WORD:
            acertou = True
            white_gaps = list(SECRET_WORD)
        else:
            print(f"\nA palavra não é '{user_request}'!")
            tentativas -= 1

# CENARIO 2 - Se o jogador tenta acerta a letra
    else:
        if user_request in attempted_letters:
            print(f"\nVocê já tentou a letra '{user_request}'! Escolha outra.")
            continue

        # CHAMANDO A SEGUNDA FUNÇÃO
        acertou_letra = process_attempt(user_request, SECRET_WORD, white_gaps, attempted_letters)

        if acertou_letra:
            print(f"\nBoa! A letra '{user_request}' está na palavra.")
        else:
            print(f"\nQue pena! A letra '{user_request}' não está na palavra.")
            tentativas -= 1

        # Verifica se o jogador completou todas as lacunas da palavra
        if "_" not in white_gaps:
            acertou = True

# --- FINALIZAÇÃO DO JOGO ---
print("\n" + "="*30)
if acertou:
    print(f"PARABÉNS! Você venceu! A palavra era: {SECRET_WORD}")
elif tentativas == 0:
    print(f"GAME OVER! Suas tentativas acabaram. A palavra era: {SECRET_WORD}")
print("="*30)