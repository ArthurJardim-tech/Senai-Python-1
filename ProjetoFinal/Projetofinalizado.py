
import random

# Dicionário contendo as receitas e seus respectivos ingredientes
# Cada ingrediente possui uma quantidade necessária

receitas = {
    "Arroz com Carne moída": {
        "Arroz": "2 xícaras",
        "Carne moída": "500 gramas",
        "Cebola": "1 unidade",
        "Alho": "2 dentes",
        "Molho de tomate": "1 sachê",
        "Sal": "a gosto",
        "Pimenta": "a gosto"
    },

    "Arroz com frango": {
        "Arroz": "2 xícaras",
        "Frango": "500 gramas",
        "Cebola": "1 unidade",
        "Alho": "2 dentes",
        "Pimentão": "1 unidade",
        "Sal": "a gosto",
        "Pimenta": "a gosto"
    },

    "Arroz e filé mignon": {
        "Arroz": "2 xícaras",
        "Cebola": "1 unidade",
        "Alho": "2 dentes",
        "Bife de filé Mignon": "400 gramas",
        "Sal": "a gosto",
        "Pimenta": "a gosto"
    },

    "Macarrão com carne": {
        "Macarrão": "500 gramas",
        "Sal": "a gosto",
        "Pimenta": "a gosto",
        "Cebola": "1 unidade",
        "Alho": "2 dentes",
        "Carne moída": "500 gramas",
        "Molho de tomate": "1 sachê"
    },

    "Pedir comida do ifood": {
        "Nenhum ingrediente": "Não precisa comprar"
    },

    "Arroz de forno": {
        "Arroz": "2 xícaras",
        "Queijo": "200 gramas",
        "Sal": "a gosto",
        "Pimenta": "a gosto",
        "Cebola": "1 unidade",
        "Alho": "2 dentes"
    }
}


# FUNÇÃO 01: Sortear os pratos do cardápio
def sorteio(dias):

    # Transforma as chaves do dicionário em uma lista
    # random.sample sorteia pratos sem repetir
    return random.sample(list(receitas), dias)


# FUNÇÃO 02: Salvar o cardápio e os ingredientes no arquivo TXT
def salvar_cardapio(cardapio):

    # Abre o arquivo em modo de escrita
    with open("cardapio.txt", "w", encoding="utf-8") as arquivo:

        # Escreve o título do arquivo
        arquivo.write("CARDÁPIO DA SEMANA\n")
        arquivo.write("========================\n\n")

        # Percorre cada prato sorteado
        for prato in cardapio:

            arquivo.write(f"PRATO: {prato}\n")

            # Acessa os ingredientes correspondentes ao prato
            ingredientes = receitas[prato]

            arquivo.write("Ingredientes:\n")

            # Percorre cada ingrediente e sua quantidade
            for ingrediente, quantidade in ingredientes.items():

                arquivo.write(f"- {ingrediente}: {quantidade}\n")

            arquivo.write("\n")


# PROGRAMA PRINCIPAL

try:

    # Pergunta quantos dias o usuário deseja planejar
    dias_inseridos_user = int(input("Quantos dias você vai planejar? "))

    # Verifica se a quantidade de dias é válida
    if dias_inseridos_user < 1 or dias_inseridos_user > len(receitas):

        print("Quantidade de dias inválida!")

    else:

        # Chama a função de sorteio
        cardapio = sorteio(dias_inseridos_user)

        # Chama a função que salva o cardápio
        salvar_cardapio(cardapio)

        print("\nCardápio gerado e salvo com sucesso!")

except ValueError:

    # Trata erros caso o usuário não digite um número inteiro
    print("Por favor, insira um número válido.")
