def soma(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def mult(n1,n2):
    return n1*n2
def div(n1,n2):
    return math.ceil(n1/n2)
def div2(n1,n2):
    return n1/n2

import math

while True:
    print()
    print()
    print(" 1) Multipicação")
    print(" 2) soma")
    print(" 3) subtração")
    print(" 4) divisão")
    print(" 0) sair")
    A=int(input("Escolha o numero de uma operação: "))
    if A==1:
        n1=float(input("Digite o primeiro numero: "))
        n2=float(input("Digite o segundo numero: "))
        print(f"Seu resultado é {mult(n1,n2)}.")
    elif A==2:
        n1=float(input("Digite o primeiro numero: "))
        n2=float(input("Digite o segundo numero: "))
        print(f"Seu resultado é {soma(n1,n2)}.")
    elif A==3:
        n1=float(input("Digite o primeiro numero: "))
        n2=float(input("Digite o segundo numero: "))
        print(f"Seu resultado é {sub(n1,n2)}.")
    elif A==4:
        n1=float(input("Digite o primeiro numero: "))
        n2=float(input("Digite o segundo numero: "))
        if n2==0:
            print("Dividir um numero por zero é um absurdo mathemático.")
        else :
            print(f"Seu resultado é aproximadamete {div(n1,n2)}, ou {div2(n1,n2):.2f}.")
    elif A==0:
        print("Operação cancelada!")
        break
    else:
        print("Operação invalida.")