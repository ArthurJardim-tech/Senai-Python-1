#nao imprime direto, serve para guardar informação
def retornar(filme):
    return f"o nome do filme é {filme}"


def dobro(n):
    print(f"o donbro de {n} é {n*2}")


#difinição da função
def saudação():
    print("Olá Senhor Arthur ")

nome=input("qual o seu nome?")
sobrenome=input("qual seu sobrenome?")
def imprimirNome(nome):
    print(f"seu nome é {nome}")
def imprimirsobrenome(sobrenome):
    print(f"seu sobrenome {sobrenome}")
def ImprimirTUDOjUNTO(nome, sobrenome):
    print(f"Entao seu nome completo é {nome} {sobrenome}.")
imprimirsobrenome(sobrenome) 
imprimirNome(nome)
ImprimirTUDOjUNTO(nome, sobrenome)

dobro(2222)

retornar("NicolasZe")#nao aparece por nao ter print

print(retornar("nicolasjacu"))#aqui eu coloquei o print