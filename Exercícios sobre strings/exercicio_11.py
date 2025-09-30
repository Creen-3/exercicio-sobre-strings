import random
palavraEscolhida = ""

# Lê um arquivo .txt de uma lista de palavras e escolhe uma aleatoriamente
with open(r'C:\Users\clayt\Downloads\Faculdade\Aulas\2025\2 Semestre\1 Bimestre\1-ALGORITMOS E PROGRAMAÇÃO II\Exercícios sobre strings\exercicio_11_lista_palavras.txt', 'r') as arquivo:
  lista = arquivo.readlines()
  numeroAleatorio = random.randint(0, len(lista)-1)
  palavraEscolhida = lista[numeroAleatorio].strip().upper() # Usa .strip() para remover espaços em branco e quebras de linha

# Execução do Jogo da Forca
qtdErros = 0
palavraForca = ['_'] * len(palavraEscolhida)  # Cria uma lista com underscores para cada letra da palavra
tentativas = []
print(f"Palavra para adivinhar: {' '.join(palavraForca)}")  # Mostra os underscores separados por espaço
while qtdErros < 6:
  # Entrada do usuário
  print(f"Tentativas até agora: {', '.join(tentativas)}")  # Mostra as tentativas já feitas
  tentativa = input("\nDigite uma letra: ").upper()

  # Verifica se a entrada é válida
  if len(tentativa) != 1 or not tentativa.isalpha():
    print("-> Entrada inválida. Por favor, digite apenas uma letra.")
    continue
  # Verifica se a letra já foi tentada
  elif tentativa in tentativas:
    print("-> Você já tentou essa letra. Tente uma diferente.")
    continue


  tentativas.append(tentativa)  # Adiciona a tentativa à lista de tentativas
  # Verifica se a tentativa está na palavra aleatória escolhida
  if tentativa in palavraEscolhida:
    # Substitui os underscores pelas letras corretas na posição correta
    for i in range(len(palavraEscolhida)):
      if tentativa == palavraEscolhida[i]:
        palavraForca[i] = tentativa  # Substitui o '_' pela letra acertada
    print(f"A palavra é: {' '.join(palavraForca)}")  # Mostra a palavra com as letras acertadas

    # Verifica se o jogador ganhou
    if '_' not in palavraForca:
      print("-> Parabéns! Você ganhou o jogo!")
      break

  else:
    qtdErros += 1
    if qtdErros < 6:
      print(f"-> Você errou pela {qtdErros}ª vez. Tente de novo!")
    else:
      print(f"-> Você errou pela {qtdErros}ª vez. Você perdeu!\nA palavra correta era: {palavraEscolhida}")