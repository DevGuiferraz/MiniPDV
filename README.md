# Sistema de Cadastro de Produtos e Cupom Fiscal

Este projeto consiste em um sistema de cadastro de produtos desenvolvido em Python para simular uma compra e gerar um cupom fiscal no final da operação.

O programa permite que o usuário informe o nome, o preço e a quantidade de cada produto. Os dados são validados para impedir nomes vazios, preços inválidos, valores menores ou iguais a zero e quantidades que não sejam números inteiros positivos.

Após o cadastro dos produtos, o sistema calcula o subtotal da compra e aplica descontos progressivos de acordo com o valor total:

- 5% de desconto para compras acima de R$ 50,00;
- 10% de desconto para compras acima de R$ 100,00;
- 15% de desconto para compras acima de R$ 200,00.

Por fim, é exibido um cupom fiscal formatado com os produtos cadastrados, suas quantidades, preços, subtotal, desconto aplicado e total final da compra.

## Funcionalidades

- Cadastro de um ou mais produtos;
- Validação do nome do produto;
- Validação do preço e da quantidade;
- Aceitação de vírgula ou ponto como separador decimal;
- Cálculo automático do subtotal;
- Aplicação de descontos progressivos;
- Exibição de cupom fiscal no terminal;
- Formatação organizada das informações da compra.

## Tecnologias utilizadas

- Python 3
- Estruturas de repetição;
- Estruturas condicionais;
- Tratamento de exceções;
- Listas e dicionários;
- Formatação de strings;
- Funções integradas como `sum()` e `format()`.

## Como executar

1. Certifique-se de ter o Python 3 instalado.
2. Clone este repositório:

```bash
git clone https://github.com/DevGuiferraz/MiniPDV.git
