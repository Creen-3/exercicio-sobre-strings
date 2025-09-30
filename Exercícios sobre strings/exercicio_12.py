# Entrada do usuário (Número de telefone)
numeroTelefone = input("Digite o número de telefone: ")

#Verifica se o número contém um traço
if '-' in numeroTelefone:
    numeroTelefone = numeroTelefone.replace("-", "")

#Verifica se o número tem 7 dígitos, se tiver, acrescenta o dígito 3 na frente
numeroTelefoneCorrigido = False
meio = len(numeroTelefone) // 2
if len(numeroTelefone) <= 7:
    numeroTelefoneCorrigido = '3' + numeroTelefone
numeroTelefone = numeroTelefone[:meio] + "-" + numeroTelefone[meio:] # Formata o número de telefone


# Imprime o resultado da validação e correção do número de telefone
print("Valida e corrige número de telefone")
print(f"Telefone: {numeroTelefone}")
if numeroTelefoneCorrigido is not False:
    print("Telefone possui 7 dígitos. Vou acrescentar o digito três na frente.")
    print(f"Telefone corrigido sem formatação: {numeroTelefoneCorrigido}")
    meio = len(numeroTelefoneCorrigido) // 2
    numeroTelefoneCorrigido = numeroTelefoneCorrigido[:meio] + "-" + numeroTelefoneCorrigido[meio:] # Formata o número de telefone
    print(f"Telefone corrigido com formatação: {numeroTelefoneCorrigido}")