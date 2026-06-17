#1
def celsius_para_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit


def metros_para_centimetros(metros):
    centimetros = metros * 100
    return centimetros


opcao = 0

while opcao != 3:

    print("\n1 - Celsius para Fahrenheit")
    print("2 - Metros para Centímetros")
    print("3 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        celsius = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(celsius)
        print("Resultado:", resultado)

    elif opcao == 2:
        metros = float(input("Digite a medida em metros: "))
        resultado = metros_para_centimetros(metros)
        print("Resultado:", resultado, "cm")

    elif opcao == 3:
        print("Programa encerrado")

    else:
        print("Opção inválida")

#2
def depositar(saldo, valor):

    if valor > 0:
        saldo += valor
    else:
        print("Valor inválido")

    return saldo


def sacar(saldo, valor):

    if valor <= 0:
        print("Valor inválido")

    elif valor > saldo:
        print("Saldo insuficiente")

    else:
        saldo -= valor

    return saldo


saldo = 0
opcao = 0

while opcao != 4:

    print("\n1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("Saldo atual: R$", saldo)

    elif opcao == 2:
        valor = float(input("Digite o valor do depósito: "))
        saldo = depositar(saldo, valor)

    elif opcao == 3:
        valor = float(input("Digite o valor do saque: "))
        saldo = sacar(saldo, valor)

    elif opcao == 4:
        print("Programa encerrado")

    else:
        print("Opção inválida")

#3
def verificar_numero(numero):

    if numero >= 0:
        return 1
    else:
        return -1


numero = int(input("Digite um número inteiro: "))

resultado = verificar_numero(numero)

print(resultado)

#4
def verificar_par(numero):

    if numero % 2 == 0:
        return 1
    else:
        return 0


numero = int(input("Digite um número inteiro: "))

resultado = verificar_par(numero)

print(resultado)

#5
def ordenar(a, b, c):

    numeros = [a, b, c]

    numeros.sort()

    print(numeros)


n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))

ordenar(n1, n2, n3)

#6
def converter_tempo(segundos):

    horas = segundos // 3600
    resto = segundos % 3600

    minutos = resto // 60
    segundos_restantes = resto % 60

    print(horas, "horas")
    print(minutos, "minutos")
    print(segundos_restantes, "segundos")


tempo = int(input("Digite o tempo em segundos: "))

converter_tempo(tempo)

#7
soma = 0
quantidade = 0

continuar = "s"

numero = float(input("Digite um número: "))

maior = numero
menor = numero

while continuar == "s":

    soma += numero
    quantidade += 1

    continuar = input("Deseja continuar? (s/n): ")

    if continuar == "s":
        numero = float(input("Digite um número: "))

        if numero > maior:
            maior = numero

        if numero < menor:
            menor = numero


media = soma / quantidade

print("Média:", media)
print("Maior número:", maior)
print("Menor número:", menor)

#8
salario_2_filhos = 0
qtd_2_filhos = 0

salario_0_filhos = 0
qtd_0_filhos = 0

salario_1_filho = 0
qtd_1_filho = 0

salario_total = 0

for i in range(100):

    nome = input("Digite o nome: ")
    salario = float(input("Digite o salário: "))
    filhos = int(input("Digite o número de filhos: "))

    salario_total += salario

    if filhos == 2:
        salario_2_filhos += salario
        qtd_2_filhos += 1

    elif filhos == 0:
        salario_0_filhos += salario
        qtd_0_filhos += 1

    elif filhos == 1:
        salario_1_filho += salario
        qtd_1_filho += 1


if qtd_2_filhos > 0:
    media_2 = salario_2_filhos / qtd_2_filhos
else:
    media_2 = 0


if qtd_0_filhos > 0:
    media_0 = salario_0_filhos / qtd_0_filhos
else:
    media_0 = 0


if qtd_1_filho > 0:
    media_1 = salario_1_filho / qtd_1_filho
else:
    media_1 = 0


media_geral = salario_total / 100

print("Média salário (2 filhos):", media_2)
print("Média salário (0 filhos):", media_0)

if media_1 > media_2:
    print("Maior média: pessoas com 1 filho")
else:
    print("Maior média: pessoas com 2 filhos")

print("Média salarial geral:", media_geral)


#9
salario_2_filhos = 0
qtd_2_filhos = 0

salario_0_filhos = 0
qtd_0_filhos = 0

salario_1_filho = 0
qtd_1_filho = 0

salario_total = 0
quantidade_pessoas = 0

continuar = "s"

while continuar == "s":

    nome = input("Digite o nome: ")
    salario = float(input("Digite o salário: "))
    filhos = int(input("Digite o número de filhos: "))

    quantidade_pessoas += 1
    salario_total += salario

    if filhos == 2:
        salario_2_filhos += salario
        qtd_2_filhos += 1

    elif filhos == 0:
        salario_0_filhos += salario
        qtd_0_filhos += 1

    elif filhos == 1:
        salario_1_filho += salario
        qtd_1_filho += 1

    continuar = input("Deseja continuar? (s/n): ")


media_geral = salario_total / quantidade_pessoas

print("Média geral:", media_geral)

#10
soma_positivos = 0
quantidade_positivos = 0

soma_negativos = 0
quantidade_negativos = 0

for i in range(100):

    numero = int(input("Digite um número inteiro: "))

    if numero >= 0:
        soma_positivos += numero
        quantidade_positivos += 1

    else:
        soma_negativos += numero
        quantidade_negativos += 1


if quantidade_positivos > 0:
    media_positivos = soma_positivos / quantidade_positivos
else:
    media_positivos = 0


if quantidade_negativos > 0:
    media_negativos = soma_negativos / quantidade_negativos
else:
    media_negativos = 0


diferenca = quantidade_positivos - quantidade_negativos

print("Soma dos positivos:", soma_positivos)
print("Quantidade negativos:", quantidade_negativos)
print("Média positivos:", media_positivos)
print("Média negativos:", media_negativos)
print("Diferença:", diferenca)
