import os
os.system("cls" if os.name == "nt" else "clear")

print("***********************************************")
print("***********************************************")
print("*            VIAGEM AO PARQUE                 *")
print("*                 VERSAO 1.0                  *")
print("*                                             *")
print("***********************************************")
print("***********************************************")
#dirigir o propio veiculo
# ir de uber

print("Menu:")
print("\t1 carro propio")
print("\t2 uber")
opcao= int(input("Opcao:"))

if opcao==1:
    print("Dirigir o próprio veículo.")
elif opcao==2:
    print("Usar o Uber.")
else:
    print("Opção invalida.")