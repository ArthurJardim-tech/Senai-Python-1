#---------------------------tuplas---------------------------------
d=int(input("qual dia do mês você nasceu? "))
m=int(input("em qual mês você nasceu? "))
a=int(input("em qual ano você nasceu? "))
tuplas = () #lista constante
data_nascimento = (d,m,a)
print(data_nascimento[2])#ano nascimento

#desempacotar a tupla

dia, mes, ano = data_nascimento

print(f"O você: {dia}/{mes}/{ano}")



#---------------------------dicionario---------------------------------
nomes = ["Brenda","Thiago","Kelvyn"]
     #categoria #dentro da categoria
aluna = {"nome": "Brenda", "idade": 25, "nota": 10}#dicionarios
aluno = {"nome": "iso bortoloto", "idade": 17, "nota": 2}

alunos = [
    {"nome": "Brenda", "idade": 25, "nota": 10},
    {"nome": "Thiago", "idade": 20, "nota": 9.9},
    {"nome": "Kelvyn", "idade": 50, "nota": 11},
]                                                   #lista de dicionarios!!!!!!!
#get serve para consultar uma informacao especifica
print(aluno.get("idade"))
print(aluno.items())

for chave, valor in aluno.items():#parametro , o que ta dentro dele
    print(f"{chave} -> {valor} " )

for i in alunos:
    print(i["nome"], "tirou a nota", i["nota"])