
# Cria um dicionário com a tradução para LeetSpeak
leetSpeak = {
  "A": "4",
  "B": "8",
  "C": "©",
  "D": "|)",
  "E": "3",
  "F": "|=",
  "G": "6",
  "H": "#",
  "I": "1",
  "J": "9",
  "K": "l<",
  "L": "|",
  "M": "^^",
  "N": "//",
  "O": "0",
  "P": "?",
  "Q": "Ω",
  "R": "Я",
  "S": "5",
  "T": "7",
  "U": "μ",
  "V": "√",
  "W": "2u",
  "X": "*",
  "Y": "¥",
  "Z": "2",
  "0": "O",
  "1": "I",
  "2": "Z",
  "3": "E",
  "4": "A",
  "5": "S",
  "6": "G",
  "7": "T",
  "8": "B",
  "9": "J"
}

# Entrada de dados do usuário
while True:
  texto = input("Digite o texto a ser traduzido para LeetSpeak (ou 0 para sair): ")
  textoLeetSpeak = ""

  # Condição de parada
  if texto == "0":
    break

  # Traduz para LeetSpeak
  texto = texto.upper()
  for i in range(len(texto)):
    if texto[i].isalpha:
      textoLeetSpeak += leetSpeak[texto[i]]
    elif texto[i].isdigit:
      textoLeetSpeak += leetSpeak[texto[i]]
    else:
      textoLeetSpeak += texto[i]

  # Imprime a tradução
  print(f"\n{textoLeetSpeak}\n")