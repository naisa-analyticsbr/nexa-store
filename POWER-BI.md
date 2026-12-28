# Nexa Store no Power BI

Este projeto usa somente dados simulados, sem vínculo com empresas ou pessoas reais.
[Baixe o relatório pronto para abrir no Power BI Desktop](powerbi/NexaStore-Portfolio-v3.pbix). Este guia documenta o modelo e as medidas.

## Importação e tipos

Importe os seis CSV da pasta `dados` por Obter dados > Texto/CSV. Separador: vírgula; codificação: UTF-8.
No Power Query, defina `data` e `metas[mes]` como Data. Converta valores monetários com a localidade Inglês (Estados Unidos), pois os arquivos usam ponto decimal. IDs são Texto; quantidade, ano, mês e dia são Inteiro. Valores monetários são Número decimal fixo.

## Modelo estrela

Crie relacionamentos de um para muitos, com direção única da dimensão para os fatos:

- produtos[produto_id] → vendas[produto_id]
- clientes[cliente_id] → vendas[cliente_id]
- vendedores[vendedor_id] → vendas[vendedor_id]
- vendedores[vendedor_id] → metas[vendedor_id]
- calendario[data] → vendas[data]

Marque calendario como tabela de datas. Não relacione diretamente calendario[data] a metas[mes]: a medida abaixo aplica os meses completos à meta. Isso evita interpretar metas mensais como diárias. Use filtros de ano e mês da tabela calendario.

## Medidas DAX

As fórmulas usam vírgulas como separador; ajuste para ponto e vírgula se sua configuração regional exigir.

```dax
Receita Líquida = SUM(vendas[receita_liquida])
Lucro Bruto = SUM(vendas[lucro_bruto])
Margem Bruta = DIVIDE([Lucro Bruto], [Receita Líquida], 0)
Vendas = COUNTROWS(vendas)
Unidades = SUM(vendas[quantidade])
Ticket Médio = DIVIDE([Receita Líquida], [Vendas], 0)

Meta Receita =
VAR MesesSelecionados =
    DISTINCT(SELECTCOLUMNS(VALUES(calendario[data]),
        "MesInicio", DATE(YEAR(calendario[data]), MONTH(calendario[data]), 1)))
RETURN
    CALCULATE(SUM(metas[meta_receita]), TREATAS(MesesSelecionados, metas[mes]))

Atingimento Meta =
VAR RecorteSemMeta =
    ISFILTERED(vendas[canal]) || ISCROSSFILTERED(produtos) || ISCROSSFILTERED(clientes)
RETURN IF(RecorteSemMeta, BLANK(), DIVIDE([Receita Líquida], [Meta Receita], 0))
```

## Primeira página

- Segmentadores: ano, mês, canal, categoria e região.
- Cartões: receita líquida, lucro bruto, margem bruta, ticket médio e atingimento de meta.
- Linha: calendario[ano_mes] e Receita Líquida.
- Barras: produtos[produto], Receita Líquida e filtro Top 5.
- Participação por canal e tabela por vendedor.
- Use a mesma paleta do HTML: fundo #F3F6FA, marinho #101D30 e verde #15A58B.

Lucro bruto considera somente o custo dos produtos. Não é lucro líquido: impostos, fretes, devoluções e despesas não estão modelados. Cada linha de vendas representa uma venda de um produto; venda_id é único. Há 10.000 vendas, com quantidades que totalizam mais de 10.000 unidades.

## Conferência

Sem filtros: receita líquida R$ 15.249.690,65; 10.000 vendas; 13.386 unidades. Compare os valores com o HTML selecionando Todos no ano e limpando os outros filtros.
