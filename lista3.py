#8
n = int(input("Digite a quantidade de números: "))

soma_pares = 0
soma_impares = 0

quantidade_pares = 0
quantidade_impares = 0

for i in range(n):
    numero = int(input("Digite um número inteiro positivo: "))

    if numero % 2 == 0:
        soma_pares += numero
        quantidade_pares += 1
    else:
        soma_impares += numero
        quantidade_impares += 1

print("Soma dos pares:", soma_pares)
print("Quantidade de pares:", quantidade_pares)

print("Soma dos ímpares:", soma_impares)
print("Quantidade de ímpares:", quantidade_impares)

#9
n = int(input("Digite um número inteiro positivo: "))

fatorial = 1

for i in range(1, n + 1):
    fatorial *= i

print("Fatorial de", n, "é:", fatorial)

#10
for numero in range(2, 20001):

    primo = True

    for divisor in range(2, numero):

        if numero % divisor == 0:
            primo = False

    if primo:
        print(numero)
