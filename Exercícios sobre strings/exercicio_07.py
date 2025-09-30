# Lê string informada pelo usuário
string = input()

# Conta espaços em branco
contadorEspaco = 0
contadorVogal = 0
for espaco in string:
    if espaco == " ":
        contadorEspaco += 1
    if espaco == "a" or espaco == "e" or espaco == "i" or espaco == "o" or espaco == "u":
        contadorVogal += 1

# Imprime resultados
print(f"Espaços em branco: {contadorEspaco}")
print(f"Vogais: {contadorVogal}")