#23) Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário.

import os
os.system("cls" if os.name == "nt" else "clear")
print()
print()
print("***********************************************")
print("***********************************************")
print("*                                             *")
print("*         CALCULADOR DE TABUADAS 3000         *")
print("*                                             *")
print("***********************************************")
print("***********************************************")
print()
print()
numero=int(input("Digite a tabuada desejada: "))
for x in range(1, 11):
    tabuada=numero * x
    print(f"A tabuada do número {numero} é {tabuada}")