#1
nomes = []
medias = []

for i in range(5):

    nome = input("Digite o nome do aluno: ")
    media = float(input("Digite a média do aluno: "))

    nomes.append(nome)
    medias.append(media)


media_geral = sum(medias) / len(medias)

acima_media = 0

print("\nAlunos e notas:")

for i in range(5):

    print(nomes[i], "-", medias[i])

    if medias[i] > media_geral:
        acima_media += 1


print("\nMédia geral da turma:", media_geral)
print("Quantidade de alunos acima da média:", acima_media)

#2
movimentacoes = []

valor = float(input("Digite um valor (0 para parar): "))

while valor != 0:

    movimentacoes.append(valor)

    valor = float(input("Digite um valor (0 para parar): "))


total_receitas = 0
total_despesas = 0

for valor in movimentacoes:

    if valor > 0:
        total_receitas += valor

    else:
        total_despesas += valor


saldo_final = total_receitas + total_despesas

print("\nRelatório Financeiro")
print("Total arrecadado:", total_receitas)
print("Total gasto:", total_despesas)
print("Saldo final:", saldo_final)

if saldo_final > 0:
    print("Lucro")

elif saldo_final < 0:
    print("Prejuízo")

else:
    print("Empate")

#3
funcionarios = ['Ana', 'Bruno', 'Carlos', 'Diana']
salarios = [1500.0, 3200.0, 1800.0, 4500.0]

for i in range(len(salarios)):

    if salarios[i] <= 2000:
        salarios[i] = salarios[i] + (salarios[i] * 0.15)

    else:
        salarios[i] = salarios[i] + (salarios[i] * 0.10)


print("Holerite:\n")

for i in range(len(funcionarios)):

    print("Nome:", funcionarios[i],
        "- Novo Salário: R$",
        salarios[i])

#4
precos = []

preco = float(input("Digite o preço do produto (negativo para sair): "))

while preco >= 0:

    precos.append(preco)

    preco = float(input("Digite o preço do produto (negativo para sair): "))


valor_bruto = sum(precos)
quantidade_produtos = len(precos)

desconto = 0

if quantidade_produtos > 10:
    desconto = valor_bruto * 0.05


valor_final = valor_bruto - desconto

print("\nQuantidade de produtos:", quantidade_produtos)
print("Valor bruto:", valor_bruto)
print("Desconto:", desconto)
print("Valor final:", valor_final)

#5
votos = [1, 2, 3, 2, 2, 1, 3, 3, 2, 1,
         2, 3, 1, 2, 3, 2, 2, 1, 3, 2]

ruim = 0
bom = 0
excelente = 0

for voto in votos:

    if voto == 1:
        ruim += 1

    elif voto == 2:
        bom += 1

    elif voto == 3:
        excelente += 1


percentual_ruim = (ruim / 20) * 100
percentual_bom = (bom / 20) * 100
percentual_excelente = (excelente / 20) * 100


print("Relatório Gerencial\n")

print("Ruim:")
print("Quantidade:", ruim)
print("Percentual:", percentual_ruim, "%\n")

print("Bom:")
print("Quantidade:", bom)
print("Percentual:", percentual_bom, "%\n")

print("Excelente:")
print("Quantidade:", excelente)
print("Percentual:", percentual_excelente, "%\n")


if ruim > bom and ruim > excelente:
    print("Avaliação vencedora: Ruim")

elif bom > ruim and bom > excelente:
    print("Avaliação vencedora: Bom")

else:
    print("Avaliação vencedora: Excelente")