votos = []

while True:
    voto = input("Vote em Ana, Bruno ou Carlos (ou 'fim' para encerrar): ").lower()

    if voto == "fim":
        break

    if voto in ["ana", "bruno", "carlos"]:
        votos.append(voto)
    else:
        print("Voto inválido!")

ana = votos.count("ana")
bruno = votos.count("bruno")
carlos = votos.count("carlos")

print("\nResultado:")
print("Ana:", ana)
print("Bruno:", bruno)
print("Carlos:", carlos)

maior = max(ana, bruno, carlos)

if [ana, bruno, carlos].count(maior) > 1:
    print("Houve empate!")
else:
    if maior == ana:
        print("Vencedor: Ana")
    elif maior == bruno:
        print("Vencedor: Bruno")
    else:
        print("Vencedor: Carlos")