#39. Boletim completo - Receba três notas e a frequência. Se qualquer nota estiver fora de 0 a 10 ou frequência fora de 0 a 100, informe dados inválidos.
#Caso contrário, calcule média; reprove por frequência abaixo de 75%, independentemente da média;
# se a frequência for suficiente, aprove com média >= 7, coloque em recuperação com média >= 5 ou reprove.
import math
t1=int(input("Digite a nota do primeiro trimestre: "))
t2=int(input("Digite a nota do segundo trimestre: "))
t3=int(input("Digite a nota do terceiro trimestre: "))
f=int(input("Digite a sua presença em %: "))
média=(t1+t2+t3)/3
if t1 > 10 or t1 < 0 or t2 > 10 or t2 < 0 or t3 > 10 or t3 < 0 or f < 0 or f > 100:
    print("Dados inválidos.")
elif f<75:
    print("Você reprovou por falta")
elif média>=7 and f>75:
    print("Parabéns você foi aprovado.")
elif média<=5 and f>75:
    print("Você esta de recuperação. ")