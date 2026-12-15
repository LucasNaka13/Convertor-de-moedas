Dólar = 5.80
Euro = 6.20
Libra = 7.41
Iene = 0.036
Franco = 6.65
Pesoargentino = 0.0035

while True:
    print("Temos as opções de converter Dólar, Euro, Franco Suiço, Libra, Iene e Peso argentino")
    moeda = input("Para qual moeda você gostaria de converter o real?").title()
    try:
        reais = float(input("Quantos reais você gostaria de converter"))
    except ValueError:
        print("Valor inválido!\n")
        continue
    if moeda == "Dólar" or moeda == "Dolar":
        print(f"R${reais:.2f}, se transformam em US${reais / Dólar:.2f}\n")
    elif moeda == "Euro":
        print(f"R${reais:.2f}, se transformam em €{reais / Euro:.2f}\n")
    elif moeda == "Libra":
        print(f"R${reais:.2f}, se transformam em £{reais / Libra:.2f}\n")
    elif moeda == "Iene":
        print(f"R${reais:.2f}, se transformam em ¥{reais / Iene:.2f}\n")
    elif moeda == "Franco" or moeda == "Franco Suiço" or moeda == "Franco suico"
        print(f"R${reais:.2f}, se transformam em CHF{reais / Franco:.2f}\n")
    elif moeda == "Peso Argentino" or moeda == "Peso":
        print(f"R${reais:.2f}, se transformam em ARS{reais / Pesoargentino:.2f}\n")
    else:
        print("Desculpe, ainda nao convertemos essa moeda ou ela não existe")

    continuar = input("gostaria de continuar convertendo? 'sim' ou 'não'")
    if continuar == "não" or continuar == "nao" or continuar == "Não" or continuar == "Nao":
        print("ok")
        break
