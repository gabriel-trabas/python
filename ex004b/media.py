def lernotas():
    n = float(input("Digite a nota do aluno(a): "))
    return n


def resultado(n1, n2):
    media = (n1 + n2) / 2
    print("nota 1:", n1)
    print("nota 2:", n2)
    print("média:", media, "Resultado:", end=" ")
    if media >= 7:
        print("Aprovado")
    else:
        print("Reprovado")


n1 = lernotas()
n2 = lernotas()
resultado(n1, n2)
