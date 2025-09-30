import string as str_module
import unicodedata

# Lê uma string do usuário
string = input("Digite uma sequência de caracteres: ")

# Converte para minúsculas, remove espaços, acento e pontuação
stringModificada = string.upper()
stringModificada = stringModificada.replace(" ", "")
stringModificada = unicodedata.normalize('NFD', stringModificada)
stringModificada = stringModificada.encode('ascii', 'ignore')
stringModificada = stringModificada.decode('utf-8')
for char in str_module.punctuation:
    stringModificada = stringModificada.replace(char, "")

# Inverte a string
stringInvertida = stringModificada[::-1]

# Verifica se a string é um palíndromo
if stringModificada == stringInvertida:
    print(f'"{string}" é um palíndromo.')
else:
    print(f'"{string}" não é um palíndromo.')
