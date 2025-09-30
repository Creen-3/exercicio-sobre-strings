# Define uma função que converte o número para extensivo
def converteParaExtenso(numero):
    unidades = ["zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove"]
    especiais = ["dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove"]
    dezenas = ["", "", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa"]

    if numero < 10:
        return unidades[numero]
    elif 10 <= numero < 20:
        return especiais[numero - 10]
    else:
        dezena = numero // 10
        unidade = numero % 10
        if unidade == 0:
            return dezenas[dezena]
        else:
            return f"{dezenas[dezena]} e {unidades[unidade]}"

# Entrada do usuário
while True:
    numero = int(input("Digite um número inteiro até 99 (-1=fim): "))
    if numero == -1:
        print("Programa encerrado.")
        break
    elif 0 <= numero <= 99:
        extenso = converteParaExtenso(numero) # Converte o número para extensivo
        print(f"O número {numero} em extensivo é: {extenso}") # Imprime o número por extenso
    else:
        print("Número inválido! Por favor, digite um número entre 0 e 99.")
        continue