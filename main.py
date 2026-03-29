"""
Projeto: Calculadora de Consumo de Energia
Autor: Wilson Brancaglioni
Versão: 1.0
Descrição: Calcula o consumo elétrico e o custo mensal dos equipamentos.
"""

def cadastrar_equipamentos():
    equipamentos = []

    while True:
        nome = input("\nNome do equipamento (ou 'sair'): ")

        if nome.lower() == "sair":
            break

        try:
            potencia = float(input("Potência (W): "))
            horas = float(input("Horas de uso por dia: "))
        except ValueError:
            print("Entrada inválida. Digite números.")
            continue

        equipamento = {
            "nome": nome,
            "potencia": potencia,
            "horas": horas
        }

        equipamentos.append(equipamento)

    return equipamentos


def calcular_consumo(equipamentos, tarifa, dias):
    total_consumo = 0
    total_valor = 0

    print("\n--- RESULTADOS ---")

    for e in equipamentos:
        consumo = (e["potencia"] * e["horas"] * dias) / 1000
        custo = consumo * tarifa

        total_consumo += consumo
        total_valor += custo

        print(f"\n{e['nome']}:")
        print(f"Consumo: {consumo:.2f} kWh")
        print(f"Custo: R$ {custo:.2f}")

    print("\n--- TOTAL ---")
    print(f"Consumo total: {total_consumo:.2f} kWh")
    print(f"Valor total: R$ {total_valor:.2f}")


def main():
    print("=== Calculadora de Consumo de Energia ===")

    try:
        tarifa = float(input("Digite a tarifa de energia (R$/kWh): "))
        dias = int(input("Digite a quantidade de dias: "))
    except ValueError:
        print("Entrada inválida.")
        return

    equipamentos = cadastrar_equipamentos()

    if len(equipamentos) == 0:
        print("Nenhum equipamento cadastrado.")
    else:
        calcular_consumo(equipamentos, tarifa, dias)


if __name__ == "__main__":
    main()