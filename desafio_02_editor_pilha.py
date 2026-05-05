texto = []

while True:
    entrada = input("Digite uma palavra ou 'desfazer' ou 'fim': ")

    if entrada == "fim":
        break

    elif entrada == "desfazer":
        if len(texto) > 0:
            texto.pop()
        else:
            print("Nada para desfazer!")

    else:
        texto.append(entrada)

    print("Texto atual:", " ".join(texto))