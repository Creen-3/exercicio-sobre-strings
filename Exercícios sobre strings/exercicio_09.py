while True:
    # Entrada de dados (Número do CPF)
    cpf = input("Digite o número do CPF (xxx.xxx.xxx-xx) [0=fim]: ")

    # Condição de parada
    if cpf == '0':
        break

    # Valida os caracteres de formação do CPF
    if len(cpf) == 14 and cpf[3] == '.' and cpf[7] == '.' and cpf[11] == '-':
        # Remove os caracteres de formação
        cpf = cpf.replace(".", "").replace("-", "")
    else:
        print("CPF inválido. Formato correto: xxx.xxx.xxx-xx")
        continue

    # Valida os digítos verificadores do CPF
    if len(cpf) == 11 and cpf.isdigit():
        # Cálculo do primeiro dígito verificador
        soma = sum(int(cpf[i]) * (10 - i) for i in range(9))
        resto = soma % 11
        if resto < 2 :
            digito1 = 0
        else:
            digito1 = 11 - resto

        # Cálculo do segundo dígito verificador
        soma = sum(int(cpf[i]) * (11 - i) for i in range(10))
        resto = soma % 11
        if resto < 2 :
            digito2 = 0
        else:
            digito2 = 11 - resto

        # Verifica se os dígitos calculados são iguais aos dígitos informados
        if int(cpf[9]) == digito1 and int(cpf[10]) == digito2:
            print("CPF válido.")
        else:
            print("CPF inválido. Dígitos verificadores incorretos.")
    else:
        print("CPF inválido. Deve conter apenas números e ter 11 dígitos.")
