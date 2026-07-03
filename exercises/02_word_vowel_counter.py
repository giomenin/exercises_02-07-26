#Peça ao usuário para digitar uma frase.
#Conte quantas palavras a frase tem.
#Conte quantas vogais (a, e, i, o, u) a frase tem, ignorando maiúsculas/minúsculas.
#Exiba os dois resultados.

phrase = input("Insira uma frase: ")
phrase = phrase.upper()

vogais = ["A", "E", "I", "O", "U", "É", "Ê", "Á", "À", "Ã", "Â", "Ó", "Ô", "Ú"]

palavras = phrase.split()
word_count = len(palavras)

vogais_count = 0

for i in phrase:
    if i in vogais:
        vogais_count+=1

print(f"Numero de palavras na frase: {word_count}")
print(f'Numero de vogais na frase: {vogais_count}')
