#1
numeros = []
pares = []
impares = []

for i in range(6):
    numero = int(input("Digite um número inteiro: "))
    numeros.append(numero)

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

print("Quantidade de pares:", len(pares))
print("Números pares:", pares)

print("Quantidade de ímpares:", len(impares))
print("Números ímpares:", impares)

#2
numeros = []
multiplos_2 = []
multiplos_3 = []

for i in range(8):
    numero = int(input("Digite um número inteiro: "))
    numeros.append(numero)

for numero in numeros:
    if numero % 2 == 0:
        multiplos_2.append(numero)

    if numero % 3 == 0:
        multiplos_3.append(numero)

print("Múltiplos de 2:", multiplos_2)
print("Múltiplos de 3:", multiplos_3)

#3
logica = []
linguagem = []

for i in range(10):
    matricula = int(input("Digite a matrícula do aluno de Lógica: "))
    logica.append(matricula)

for i in range(8):
    matricula = int(input("Digite a matrícula do aluno de Linguagem de Programação: "))
    linguagem.append(matricula)

print("Matrículas que aparecem nas duas disciplinas:")

for matricula in logica:
    if matricula in linguagem:
        print(matricula)

#4
lista_a = []

for i in range(8):
    valor = int(input("Digite um valor inteiro: "))
    lista_a.append(valor)

maior = lista_a[0]

for valor in lista_a:
    if valor > maior:
        maior = valor

print("Maior valor da lista:", maior)

#5
lista_a = []
lista_b = []

for i in range(6):
    valor = float(input("Digite um valor para a lista A: "))
    lista_a.append(valor)

for i in range(6):
    valor = float(input("Digite um valor para a lista B: "))
    lista_b.append(valor)

for i in range(6):
    lista_a[i] = lista_a[i] + lista_b[i]

print("Lista A após a soma:", lista_a)