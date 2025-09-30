import random
palavraEscolhida = ""

# Lê um arquivo .txt de uma lista de palavras e escolhe uma aleatoriamente
with open(r'C:\Users\clayt\Downloads\Faculdade\Aulas\2025\2 Semestre\1 Bimestre\1-ALGORITMOS E PROGRAMAÇÃO II\Exercícios sobre strings\exercicio_13_lista_palavras.txt', 'r') as arquivo:
  lista = arquivo.readlines()
  numeroAleatorio = random.randint(0, len(lista)-1)
  palavraEscolhida = lista[numeroAleatorio].strip().upper() # Usa .strip() para remover espaços em branco e quebras de linha

# Embaralha a palavra escolhida
palavraEmbaralhada = ''.join(random.sample(palavraEscolhida, len(palavraEscolhida))) # Usa random.sample para embaralhar a palavra escolhida

# Execução do Jogo da Forca
qtdErros = 0
print(f"Palavra embaralhada: {palavraEmbaralhada}")  # Mostrar a palavra embaralhada
while qtdErros < 6:
    # Entrada do usuário
    tentativa = input("Digite a palavra desembaralhada: ").upper()

    # Verifica se a tentativa é igual a palavra escolhida aleatoriamente
    if tentativa == palavraEscolhida:
        print(f"\nPalavra desembaralhada: {palavraEscolhida}")
        print("Você ganhou o jogo! Parabéns!\n")
        break
    else:
        qtdErros += 1
        if qtdErros < 6:
            print(f"\nPalavra embaralhada: {palavraEmbaralhada}")  # Mostrar a palavra embaralhada novamente
            print(f"Você errou! Tentativas restantes: {6 - qtdErros}\n")
        else:
            print(f"\nVocê perdeu! A palavra correta era: {palavraEscolhida}\n")