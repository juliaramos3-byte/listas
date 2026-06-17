#1
def mensagem():
    print("OI")


mensagem()

#2
def mostrar_texto(texto):
    print(texto)


frase = input("Digite um texto: ")

mostrar_texto(frase)

#3
def mostrar_texto(texto):
    print(texto)
    return "Ok"


frase = input("Digite um texto: ")

resultado = mostrar_texto(frase)

print(resultado)

#4
def bhaskara(a, b, c):

    delta = (b ** 2) - (4 * a * c)

    if delta < 0:
        print("Não é possível calcular raízes reais")

    else:
        raiz1 = (-b + delta ** 0.5) / (2 * a)
        raiz2 = (-b - delta ** 0.5) / (2 * a)

        print("Raiz 1:", raiz1)
        print("Raiz 2:", raiz2)


a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

bhaskara(a, b, c)

#5
def numero_perfeito(numero):

    soma = 0

    for i in range(1, numero):

        if numero % i == 0:
            soma += i

    if soma == numero:
        return 1
    else:
        return 0


numero = int(input("Digite um número: "))

resultado = numero_perfeito(numero)

print(resultado)