# Fatores de conversão tendo o metro (m) como unidade base
FATORES_PARA_METROS = {
    "km": 1000.0,
    "m": 1.0,
    "cm": 0.01,
    "mm": 0.001,
    "mi": 1609.344,
}

NOMES_UNIDADES = {
    "km": "Quilômetro",
    "m": "Metro",
    "cm": "Centímetro",
    "mm": "Milímetro",
    "mi": "Milha",
}


def exibir_menu() -> None:

    print("\nUnidades disponíveis:")
    for sigla, nome in NOMES_UNIDADES.items():
        print(f"  [{sigla}] - {nome}")


def obter_unidade(mensagem: str) -> str:

    while True:
        unidade = input(mensagem).strip().lower()
        if unidade in FATORES_PARA_METROS:
            return unidade
        print(
            f"Unidade '{unidade}' inválida. "
            f"Escolha entre: {', '.join(FATORES_PARA_METROS.keys())}."
        )


def obter_valor() -> float:

    while True:
        entrada = input("Digite o valor a converter: ").strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor < 0:
                print("Por favor, digite um valor maior ou igual a zero.")
                continue
            return valor
        except ValueError:
            print("Valor inválido! Digite apenas números (ex: 10 ou 2.5).")


def converter_comprimento(valor: float, origem: str, destino: str) -> float:

    valor_em_metros = valor * FATORES_PARA_METROS[origem]
    return valor_em_metros / FATORES_PARA_METROS[destino]


def formatar_resultado(numero: float) -> str:

    if numero == 0:
        return "0"
    formatado = f"{numero:.8f}".rstrip("0").rstrip(".")
    return formatado if formatado else "0"


def main() -> None:
    print("=== Sistema Conversor de Comprimentos ===")

    while True:
        exibir_menu()

        origem = obter_unidade("\nConverter DE (sigla): ")
        destino = obter_unidade("Converter PARA (sigla): ")
        valor = obter_valor()

        resultado = converter_comprimento(valor, origem, destino)

        valor_fmt = formatar_resultado(valor)
        resultado_fmt = formatar_resultado(resultado)

        print(f"\nResultado: {valor_fmt} {origem} = {resultado_fmt} {destino}")

        continuar = input("\nDeseja fazer outra conversão? (s/n): ").strip().lower()
        if continuar != "s":
            print("Encerrando o conversor. Até mais!")
            break


if __name__ == "__main__":
    main()