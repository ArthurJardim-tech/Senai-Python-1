#criar uma lista

frutas=["Maçã","Banana","abóbora","tomate","morango"]
print(*frutas)
print(*frutas, sep= ", ")

print(f"A fruta do indice 2 é {frutas[2]} ")

#adicionar um item no fim da lista

frutas.append("Pera") #append= acrescentar / nesse caso adiciona pera a lista

print(frutas) #teste

#incluir um item em qualquer lugar da lista

frutas.insert(0, "Crambola")#insere carambola na posição 0

print(frutas)#teste

#excluir um item da lista

frutas.remove("Banana")#remove pelo nome
frutas.pop(0)#remove pelo indice
print(frutas,)

#organizar em ordem alfabetica
#sort -> prioriza letras maiusculas
frutas.sort(key=str.lower)
print(frutas)

#imprimir um a um os iens

print(len(frutas))
inten_compra = ["avore de natal", "bolinhas", "pisca pisca"]
x=0 
for item in (inten_compra):
    print()
    print(item)

print()