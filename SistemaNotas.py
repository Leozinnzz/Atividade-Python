
alunos = {}

def calcular_media(notas):
    soma = 0
    cont = 0
    for k, v in notas.items():
        if k != "Media":
            soma += v
            cont += 1
    return soma / cont

def interface():   
    nomesA = []
    nomesD = []

    numAlunos = int(input("Digite a quantidade de alunos: "))
    numDis = int(input("Digite a quantidade de disciplinas: "))

    for i in range(numAlunos):
        nome = input(f"Digite nome do aluno {i+1}: ")
        nomesA.append(nome)

    for j in range(numDis):
        nomeDis = input(f"Digite o nome da disciplina {j+1}: ")
        nomesD.append(nomeDis)

    for aluno in nomesA:
        alunos[aluno] = {}
        for disciplinas in nomesD:
            alunos[aluno][disciplinas] = float(input(f"Nota de {aluno} em {disciplinas} "))

    for aluno in alunos:
        alunos[aluno]["Media"] = calcular_media(alunos[aluno])


    return nomesD

def alunos_lista(alunos_dict):
    lista = []
    for nome, dados in alunos_dict.items():
        lista.append({
            "nome": nome, 
            "dados": dados
        })

    return lista


def boletim(lista_alunos, disciplinas): 
    print("\nAluno\t", end="")
    for d in disciplinas:
        print(f"{d}\t", end="")
    print("Média")

    print("-" * 40)

    for aluno in lista_alunos:
        print(f"{aluno['nome']}\t", end="")
        for d in disciplinas:
            print(f"{aluno['dados'][d]:.1f}\t", end="")
        print(f"{aluno['dados']['Media']:.2f}")

def estatisticas(lista_alunos):
    todas_notas = []
    for aluno in lista_alunos:
        for key, valor in aluno["dados"].items():
            if key != "Media":
                todas_notas.append(valor)


    maior = max(todas_notas)
    menor = min(todas_notas)

    melhor = max(lista_alunos, key=lambda a: a["dados"]["Media"])
    pior = min(lista_alunos, key=lambda a: a["dados"]["Media"])

    print("\nEstatisticas da turma\n")
    print(f"Maior nota: {maior}")
    print(f"Menor nota {menor}")
    print(f"Melhor aluno: {melhor['nome']} ({melhor['dados']['Media']:.2f})")
    print(f"Pior aluno: {pior['nome']} ({pior['dados']['Media']:.2f})")


#Programa principal 

disciplinas = interface()
lista_alunos = alunos_lista(alunos)

while True:

    print("""
    1 - Mostrar boletim
    2 - Ordenar por nome
    3 - Ordenar por média
    4 - Mostrar estatísticas
    5 - Sair
""")

    opc = input("Escolha: ")

    if opc == "1":
        boletim(lista_alunos, disciplinas)

    elif opc == "2":
        lista_alunos.sort(key=lambda a: a["nome"])
        print("\nAlunos ordenados pelo nome\n")

    elif opc == "3":
        lista_alunos.sort(key=lambda a: a["dados"]["Media"], reverse=True)
        print("\nAlunos Ordenados pela media\n")

    elif opc == "4":
        estatisticas(lista_alunos)

    elif opc == "5":
        print("Encerrando o sistema")
        break

    else:
        print("Opcao invalida! Tente novamente")
        continue
