# Define qual a nota inicial do usuário
nota = 1

# Questão
Q1 = "Quanto é 2 + 2?   a) 2   b) -4    c) 22   d) 4"
print(Q1)

correta = "d" # Resposta certa da questão
erradas = ["a", "b", "c"] # Respostas erradas da questão
resposta_valida = False

# Laço para que em respostas invalidas se repita a questão
while not resposta_valida:
    # Confere a resposta
    R1 = input("Sua resposta: ")
    if R1 == correta:
        print("CORRETO ✅")
        nota += 1
        resposta_valida = True
    elif R1 in erradas:            
        print("ERRADO ❌")
        resposta_valida = True
    else:
        print("Resposta inválida. Responda novamente")
        resposta_valida = False
        

nota_str = str(nota) # Nota em formato de string para haver o print da nota
print("Sua nota: " + nota_str)

# Checa se o usuário passou
if nota >= 2:
    print("Aprovado")
else:
    print("Reprovado")
