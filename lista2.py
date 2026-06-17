#5
contador = 0

for i in range(5):
    numero = float(input("Digite um número: "))

    if numero > 100:
        contador += 1

print("Quantidade de números maiores que 100:", contador)

#7
numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print("É PAR!")
else:
    print("É ÍMPAR!")

#14
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print("Média:", media)

if media >= 8:
    print("Conceito A")
elif media >= 7:
    print("Conceito B")
elif media >= 6:
    print("Conceito C")
elif media >= 5:
    print("Conceito D")
else:
    print("Conceito E")

#15
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print("Média:", media)

if media >= 7:
    print("Aprovado")
elif media >= 3:
    print("Exame")

    nota_exame = 12 - media

    print("Nota mínima no exame:", nota_exame)
else:
    print("Reprovado")

#16
print("Tipos de bilhete:")
print("1 - Unitário")
print("2 - Duplo")
print("3 - 10 viagens")

tipo = int(input("Escolha o tipo do bilhete: "))
valor_pago = float(input("Digite o valor pago: "))

if tipo == 1:
    preco = 1.30
elif tipo == 2:
    preco = 2.60
elif tipo == 3:
    preco = 12.00
else:
    print("Tipo inválido")
    preco = 0

if preco > 0:
    quantidade = int(valor_pago // preco)
    troco = valor_pago - (quantidade * preco)

    print("Quantidade de bilhetes:", quantidade)
    print("Troco: R$", troco)

#17
lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))

if lado1 < lado2 + lado3 and lado2 < lado1 + lado3 and lado3 < lado1 + lado2:

    print("Os valores formam um triângulo")

    if lado1 == lado2 and lado2 == lado3:
        print("Triângulo Equilátero")

    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Triângulo Isósceles")

    else:
        print("Triângulo Escaleno")

else:
    print("Os valores não formam um triângulo")