notaA= float(input("digite a primeira nota : "))
notaB= float(input("digite a segunda nota : "))

#calcular a media

mediafinal = (notaA + notaB) / 2

#verificação

if mediafinal >= 7:
    print("A Média: %.1f - Aprovado" % mediafinal  )
else:
    print("A Média: %.1f - Reprovado" % mediafinal  )
