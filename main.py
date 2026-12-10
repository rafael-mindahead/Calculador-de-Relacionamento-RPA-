parcela = 12000
RPA = 0 ##relacao parcela aluguel
aluguel = 5000
ListaParcelas = []
listaAluguel = []
listaReducao = []
listaValorizacao = []
listaRPAMes = []
listaRPAAno = []
listaDeCalculo = []
listaDeMedias = []
def FuncaoBase(ListaParcelas, parcela):
    for i in range(120):
        i = parcela
        ListaParcelas.append(i)
    return ListaParcelas
def FuncaoAluguel(aluguel, listaAluguel):
    for i in range(120):
        i = aluguel
        listaAluguel.append(i)
    return listaAluguel
def FuncaoValorizacao(aluguel, listaValorizacao):
    condicao = 0
    while condicao < 10:
        for i in range(0, 12):
            if i == 11:
                aluguel = aluguel * 1.06
                condicao += 1
        listaValorizacao.append(aluguel)
    return listaValorizacao
#print(FuncaoValorizacao(aluguel, listaValorizacao))
def FuncaoReducao(parcela, listaReducao):
    condicao = 0
    while condicao < 120:
        for i in range(0, 12):
            if i == 11:
                parcela = parcela - 50
                condicao += 1
        listaReducao.append(parcela)
    return listaReducao
#print(FuncaoReducao(parcela, listaReducao))
def FuncaoCalculo(ListaParcelas, listaAluguel, listaRPAMes, listaReducao, listaValorizacao, listaDeCalculo, FuncaoBase, FuncaoAluguel, FuncaoReducao, FuncaoValorizacao):
    FuncaoBase(ListaParcelas, parcela)
    FuncaoAluguel(aluguel, listaAluguel)
    FuncaoReducao(parcela, listaReducao)
    FuncaoValorizacao(aluguel, listaValorizacao)
    a = 0
    indice = 0
    for i in listaReducao:
        Iji = i
        soma = i - listaValorizacao[indice]
        impacto = 100 - ((soma/Iji) *100)
        listaDeCalculo.append(soma)
        listaRPAMes.append(impacto)
        a +=1
        if a == 12:
            indice += 1 
            a = 0
    return listaDeCalculo
#print(FuncaoCalculo(ListaParcelas, listaAluguel, listaRPAMes, listaReducao, listaValorizacao, listaDeCalculo, FuncaoBase, FuncaoAluguel, FuncaoReducao, FuncaoValorizacao))
def FuncaoMedia(listaDeCalculo,FuncaoCalculo, listaDeMedias):
    FuncaoCalculo(ListaParcelas, listaAluguel, listaRPAMes, listaReducao, listaValorizacao, listaDeCalculo, FuncaoBase, FuncaoAluguel, FuncaoReducao, FuncaoValorizacao)
    for i in listaRPAMes:
        print(f"{i:.2f}%")
#print(FuncaoMedia(listaDeCalculo,FuncaoCalculo, listaDeMedias))
def MediaRPA(listaRPAMes, listaRPAAno, FuncaoCalculo):
    FuncaoCalculo(ListaParcelas, listaAluguel, listaRPAMes, listaReducao, listaValorizacao, listaDeCalculo, FuncaoBase, FuncaoAluguel, FuncaoReducao, FuncaoValorizacao)
    z = 0
    listaInter = []
    for i in listaRPAMes:
        listaInter = []
        listaInter.append(i)
        z += 1
        if z == 12:
            media = sum(listaInter)/len(listaInter)
            listaRPAAno.append(media)
            z = 0
    for j in listaRPAAno:
        print(f"{j:.2f}%")
(MediaRPA(listaRPAMes, listaRPAAno, FuncaoCalculo))