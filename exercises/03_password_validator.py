password = input("Insira sua senha: ")

problems_found = []

if len(password) < 8:
    problems_found.append("A senha deve ter pelo menos 8 caracteres.")

if not any(c.isupper() for c in password):
    problems_found.append("A senha deve conter pelo menos uma letra maiúscula.")

if not any(c.islower() for c in password):
    problems_found.append("A senha deve conter pelo menos uma letra minúscula.")

if not any(c.isdigit() for c in password):
    problems_found.append("A senha deve conter pelo menos um número.")

if len(problems_found) != 0:
    for i in problems_found:
        print(f'- {i}')
else:
    print("Senha definida com sucesso!")