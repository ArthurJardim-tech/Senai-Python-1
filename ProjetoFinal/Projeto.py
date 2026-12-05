
import random

receitas = {
    "Arroz com Carne moída": ["Arroz", "Carne moída", "cebola", "alho", "Molho de tomate", "Sal", "Pimenta"],
    "Arroz com frango": ["Arroz", "Frango", "Cebola", "Alho", "Pimentão", "Sal", "Pimenta"],
    "Arroz e filé mignon": ["Arroz", "Cebola", "Alho", "Bife de filé Mignon", "Sal", "Pimenta"],
    "Macarrão com carne": ["Macarrão", "Sal", "Pimenta", "Cebola", "Alho", "Carne moída", "Molho de tomate"],
    "Pedir comida do ifood": [""],
    "Arroz de forno": ["Arroz", "Queijo", "Sal", "Pimenta", "Cebola", "Alho"]
}

# Função 01: Sortear cardápio
def sorteio(dias):
    return random.sample(list(receitas), dias)

# Função 02: Salvar cardápio em um arquivo .txt
def salvar_cardapio(cardapio):
    with open("cardapio.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("Cardápio da semana:\n")

        for prato in cardapio:
            arquivo.write(f"- {prato}\n")

try:
    dias_inseridos_user = int(input("Quantos dias você vai planejar? "))

    cardapio = sorteio(dias_inseridos_user)

    salvar_cardapio(cardapio)

    print("Cardápio salvo com sucesso!")

except ValueError:
    print("Por favor, insira um número válido.")
