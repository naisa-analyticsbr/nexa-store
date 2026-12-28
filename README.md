# Nexa Store · Inteligência comercial

Projeto de portfólio de Naisa: dashboard em HTML, CSS e JavaScript, com dados inteiramente fictícios de uma loja de tecnologia. Sem dependências externas, rastreadores ou credenciais.

## Abrir

Abra `index.html` no navegador. O arquivo `base.js` permite abrir por duplo clique sem servidor. Mantenha os arquivos juntos.

## Funcionalidades

Filtros por ano, mês, canal, categoria e região; indicadores de receita líquida, lucro bruto, margem bruta, ticket médio e metas; gráficos mensais, canais e produtos; ranking por vendedor; exportação CSV do recorte atual. A seleção inicial é 2025.

## Base

Dados de 01/01/2024 a 31/12/2025: 10.000 vendas, 1.000 clientes fictícios, 15 produtos, cinco vendedores e 120 metas mensais. A geração inclui sazonalidade e crescimento simulados; não representa tendências reais de mercado. Não há conexão com uma API nesta versão.

Os CSV usam vírgula como separador, ponto decimal e UTF-8 com BOM. JSON e base.js contêm a mesma base. Rode `python gerar_base.py` para reproduzir os arquivos (semente 42).

## Dicionário dos dados

| Tabela | Grão e conteúdo |
| --- | --- |
| vendas | Uma venda de um produto por linha; IDs, data, canal, quantidade, receita bruta, desconto, receita líquida, custo e lucro bruto |
| produtos | Um produto por linha; nome, categoria, preço de lista e custo unitário |
| clientes | Um cliente fictício por linha; ID, nome genérico, UF e região |
| vendedores | Um vendedor fictício por linha |
| metas | Uma meta de receita líquida por vendedor e mês |
| calendario | Um dia por linha, incluindo ano, mês, dia e ano_mes |

Receita líquida = receita bruta − desconto. Lucro bruto = receita líquida − custo dos produtos. Ticket médio = receita líquida / número de vendas. Margem bruta = lucro bruto / receita líquida. Atingimento = receita líquida / meta. Custos não incluem despesas operacionais, impostos, frete ou devoluções.

As metas só têm granularidade mensal por vendedor. No HTML, atingimento fica indisponível quando há filtro por canal, categoria ou região, para evitar comparações com metas de outro escopo. Todos os filtros alteram os demais gráficos e a exportação. Limpar filtros restaura 2025.

## Demonstração e Power BI

- [Abrir dashboard interativo](https://nexa-store-ls2x.onrender.com/)
- [Baixar a versão atual do Power BI](powerbi/NexaStore-Portfolio-v3.pbix)
- [Consultar modelo e medidas DAX](POWER-BI.md)

A versão Power BI tem duas páginas (Visão comercial e Produtos e rentabilidade), seis tabelas, cinco relacionamentos e dez medidas DAX. Cabeçalhos, valores das tabelas e rodapés foram centralizados na versão atual. Os dados estão incorporados no PBIX para exploração local no Power BI Desktop.

A base é a mesma do site. Totais conferidos: receita líquida de R$ 15.249.690,65, 10.000 vendas e 13.386 unidades.
