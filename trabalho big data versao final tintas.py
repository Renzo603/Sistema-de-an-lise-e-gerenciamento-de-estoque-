import pandas as pd
import os

ARQUIVO = "estoque.csv"

# ---------------------------------------------------------
# INICIALIZA O ARQUIVO CSV COM PRODUTOS DE EXEMPLO
# ---------------------------------------------------------
def inicializar_arquivo():
    dados_iniciais = [
        {"Prodotto": "tinta blu", "Categoria": "pittura", "Quantità": 10},
        {"Prodotto": "cemento CP32", "Categoria": "opera", "Quantità": 25}
    ]

    # Se não existir, cria com os produtos
    if not os.path.exists(ARQUIVO):
        df = pd.DataFrame(dados_iniciais)
        df.to_csv(ARQUIVO, index=False)
        print("Archivio creato con 2 prodotti di esempio!")
        return

    # Se existir mas estiver vazio → recria com os produtos
    df = pd.read_csv(ARQUIVO)

    if df.empty:
        df = pd.DataFrame(dados_iniciais)
        df.to_csv(ARQUIVO, index=False)
        print("Archivio estava vazio. Prodotti di esempio foram adicionados!")
    else:
        print("Archivio caricato con sucesso.")


# ---------------------------------------------------------
# CONSULTAR PRODUTOS
# ---------------------------------------------------------
def consultar_produtos():
    print("\n--- PRODOTTI REGISTRATI ---")
    df = pd.read_csv(ARQUIVO)

    if df.empty:
        print("Nessun prodotto registrato.")
    else:
        print(df.to_string(index=False))


# ---------------------------------------------------------
# CADASTRAR PRODUTO
# ---------------------------------------------------------
def cadastrar_produto():
    print("\n--- REGISTRA I PRODOTTI ---")
    produto = input("Prodotto: ").strip()
    categoria = input("Categoria: ").strip()

    try:
        quantidade = int(input("Quantitá: "))
    except:
        print("Quantitá inválida, usando 0.")
        quantidade = 0

    df = pd.read_csv(ARQUIVO)

    if produto in df["Prodotto"].values:
        df.loc[df["Prodotto"] == produto, "Quantitá"] += quantidade
        print("Quantitá aggiornata!")
    else:
        novo = {"Prodotto": produto, "Categoria": categoria, "Quantitá": quantidade}
        df = pd.concat([df, pd.DataFrame([novo])], ignore_index=True)
        print("Prodotto registrato!")
    df.to_csv(ARQUIVO, index=False)


# ---------------------------------------------------------
# REGISTRAR SAÍDA
# ---------------------------------------------------------
def registrar_saida():
    print("\n--- REGISTRO SAÍDA ---")
    df = pd.read_csv(ARQUIVO)

    produto = input("Prodotto: ").strip()

    if produto not in df["Prodotto"].values:
        print("Prodotto non trovato!")
        return

    try:
        quantidade = int(input("Quantitá a ritirare: "))
    except:
        print("Quantitá inválida.")
        return

    estoque_atual = df.loc[df["Prodotto"] == produto, "Quantitá"].values[0]

    if quantidade > estoque_atual:
        print(f"Quantitá insufficiente! Stock attuale: {estoque_atual}")
        return

    df.loc[df["Prodotto"] == produto, "Quantitá"] -= quantidade
    df.to_csv(ARQUIVO, index=False)
    print("Uscita registrata con successo!")


# ---------------------------------------------------------
# RELATÓRIO BIG DATA
# ---------------------------------------------------------
def relatorio():
    print("\n--- RELATÓRIO BIG DATA ---")
    df = pd.read_csv(ARQUIVO)

    if df.empty:
        print("Nessun dato per l'analisi.")
        return

    print("\nQuantitá totale di articoli:", df["Quantitá"].sum())

    print("\nQuantitá per categoria:")
    print(df.groupby("Categoria")["Quantitá"].sum())

    produto_top = df.loc[df["Quantitá"].idxmax()]
    print(f"\nProdotto con il maggior stock: {produto_top['Prodotto']} ({produto_top['Quantitá']} unità)")

# ---------------------------------------------------------
# MENU PRINCIPAL
# ---------------------------------------------------------
def menu():
    inicializar_arquivo()

    while True:
        print("\nCiao! Scegli un'opzione:")
        print("1 - Consultare i prodotti registrati")
        print("2 - Registrare un prodotto")
        print("3 - Registrare l'uscita dal magazzino")
        print("4 - Rapporto Big Data")
        print("5 - Uscire")

        opc = input("Opzione: ")

        if opc == "1":
            consultar_produtos()
        elif opc == "2":
            cadastrar_produto()
        elif opc == "3":
            registrar_saida()
        elif opc == "4":
            relatorio()
        elif opc == "5":
            print("Programma terminato.")
            break
        else:
            print("Opzione non valida, riprova!")

import os
print(os.getcwd())


menu()
