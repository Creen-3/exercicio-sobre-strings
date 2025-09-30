# Lista com os nomes dos meses
meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
# Lê a data de nascimento no formato dd/mm/aaaa
dataNascimento = input("Data de Nascimento (dd/mm/aaaa): ")
# Divide a data em dia, mês e ano
dia, mes, ano = dataNascimento.split("/")
# Imprime a data por extenso
print(f"Você nasceu em {int(dia)} de {meses[int(mes)-1]} de {ano}.")