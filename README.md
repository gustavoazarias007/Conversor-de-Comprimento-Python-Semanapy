# Conversor-de-Comprimento-Python-Semanapy

# 📏 Conversor de Comprimentos em Python

## Sobre o projeto

O **Conversor de Comprimentos** é um sistema desenvolvido em Python que permite converter valores entre diferentes unidades de medida de comprimento. O programa funciona por meio de um menu interativo no terminal, permitindo que o usuário escolha a unidade de origem, a unidade de destino e o valor desejado.

## Unidades disponíveis

O sistema trabalha com cinco unidades de medida:

| Sigla | Unidade |
|---|---|
| km | Quilômetro |
| m | Metro |
| cm | Centímetro |
| mm | Milímetro |
| mi | Milha |

## Funcionamento do código

O código foi organizado em funções para separar as responsabilidades e facilitar a compreensão e manutenção do programa.

- **FATORES_PARA_METROS:** armazena os fatores de conversão de cada unidade em relação ao metro, utilizado como unidade base.
- **NOMES_UNIDADES:** relaciona as siglas às suas respectivas unidades de medida.
- **exibir_menu():** apresenta as unidades disponíveis para conversão.
- **obter_unidade():** recebe a unidade escolhida pelo usuário e verifica se ela é válida.
- **obter_valor():** solicita o valor que será convertido, validando a entrada e impedindo números negativos.
- **converter_comprimento():** realiza o cálculo da conversão utilizando o metro como referência.
- **formatar_resultado():** organiza os valores exibidos, removendo casas decimais desnecessárias.
- **main():** controla a execução do programa, organiza as etapas da conversão e permite realizar novas operações.

## Lógica de conversão

O sistema utiliza o metro como unidade de referência para realizar os cálculos.

Primeiro, converte o valor informado para metros. Em seguida, transforma esse resultado na unidade de destino.

**Exemplo:**

```python
valor_em_metros = valor * FATORES_PARA_METROS[origem]
resultado = valor_em_metros / FATORES_PARA_METROS[destino]
```

## Validações implementadas

- Verificação de unidades de medida válidas.
- Impedimento de valores negativos.
- Tratamento de entradas numéricas inválidas.
- Aceitação de números decimais utilizando ponto ou vírgula.
- Opção de realizar múltiplas conversões na mesma execução.

## Tecnologias utilizadas

- **Python 3**

## Como executar

1. Instale o Python 3.
2. Baixe o arquivo `conversor_de_comprimento.py`.
3. Abra o terminal na pasta onde o arquivo está localizado.
4. Execute o comando:

```bash
python conversor_de_comprimento.py
```

## Objetivo do projeto

Praticar conceitos fundamentais de programação em Python, como funções, estruturas de repetição, condicionais, dicionários, tratamento de exceções e operações matemáticas.

O projeto também busca desenvolver a organização do código e a criação de soluções interativas por meio do terminal.
