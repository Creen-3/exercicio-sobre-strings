# Lê o nome do usuário
nome = input("Digite seu nome: ")
# Converte o nome para maiúsculas
nome = nome.upper()
# Imprime o nome na vertical em escada invertida
for i in range(len(nome)):
    print(nome[:len(nome)-i])