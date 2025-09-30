strings = [] # Guarda as strings lidas
lengths = [] # Guarda os comprimentos das strings

# Lê as strings
for i in range(2):
    str = input(f"Digite a string {i+1}: ")
    strings.append(str)
    lengths.append(len(str))

# Imprime os resultados
for i in range(2):
    print(f"String {i+1}: {strings[i]}")
for i in range(2):
    print(f"Tamanho de {strings[i]}: {lengths[i]} caracteres")
if lengths[0] == lengths[1]:
    print(f"As duas strings são de tamanhos iguais.")
else:
    print(f"As duas strings são de tamanhos diferentes.")
if strings[0] == strings[1]:
    print(f"As duas strings possuem conteúdo igual.")
else:
    print(f"As duas strings possuem conteúdo diferente.")