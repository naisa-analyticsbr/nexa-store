"""Gera dados inteiramente fictícios e reproduzíveis da Nexa Store."""
import csv, json, random, calendar
from pathlib import Path
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'dados'
DATA.mkdir(exist_ok=True)
r = random.Random(42)
produtos = [
 ('P01','Notebook Horizon','Computadores',3899,2690),
 ('P02','Notebook Pulse','Computadores',5499,3790),
 ('P03','Monitor 27 polegadas','Monitores',1399,860),
 ('P04','Monitor ultrawide','Monitores',2499,1640),
 ('P05','Teclado mecânico','Periféricos',349,145),
 ('P06','Mouse sem fio','Periféricos',159,63),
 ('P07','Headset Studio','Áudio',449,210),
 ('P08','Caixa Bluetooth','Áudio',299,125),
 ('P09','Webcam Full HD','Periféricos',249,109),
 ('P10','Hub USB-C','Acessórios',189,72),
 ('P11','SSD 1 TB','Armazenamento',499,310),
 ('P12','SSD 512 GB','Armazenamento',289,167),
 ('P13','Suporte de notebook','Acessórios',129,42),
 ('P14','Carregador 65 W','Acessórios',199,81),
 ('P15','Tablet Nova','Tablets',1899,1250),
]
vendedores = [('V01','Ana Lima'),('V02','Bruno Costa'),('V03','Carla Souza'),('V04','Diego Alves'),('V05','Elisa Rocha')]
locais = [('SP','Sudeste'),('RJ','Sudeste'),('MG','Sudeste'),('PR','Sul'),('RS','Sul'),('SC','Sul'),('BA','Nordeste'),('PE','Nordeste'),('CE','Nordeste'),('GO','Centro-Oeste'),('DF','Centro-Oeste'),('PA','Norte'),('AM','Norte')]
clientes=[]
for i in range(1,1001):
 uf,reg=r.choice(locais)
 clientes.append(dict(cliente_id=f'C{i:04}',cliente=f'Cliente {i:04}',uf=uf,regiao=reg))
pesos=[]
dias=[]
inicio=date(2024,1,1)
for n in range(731):
 d=inicio+timedelta(days=n)
 dias.append(d)
 pesos.append((1.25 if d.year==2025 else 1)*({11:1.9,12:1.6,1:.8}.get(d.month,1))*(.75 if d.weekday()>4 else 1))
rows=[]
for i,d in enumerate(sorted(r.choices(dias,weights=pesos,k=10000)),1):
 p=r.choice(produtos); c=r.choice(clientes); v=r.choice(vendedores)
 qtd=r.choices([1,2,3,4],[75,18,5,2])[0]
 desc=r.choices([0,.05,.10,.15],[50,30,17,3])[0]
 bruto=round(p[3]*qtd,2); desconto=round(bruto*desc,2); receita=round(bruto-desconto,2); custo=round(p[4]*qtd,2)
 rows.append(dict(venda_id=f'NXS{i:05}',data=d.isoformat(),produto_id=p[0],cliente_id=c['cliente_id'],vendedor_id=v[0],canal=r.choices(['Site','Loja física','WhatsApp'],[50,30,20])[0],quantidade=qtd,receita_bruta=bruto,desconto=desconto,receita_liquida=receita,custo_produtos=custo,lucro_bruto=round(receita-custo,2)))
products=[dict(zip(['produto_id','produto','categoria','preco_lista','custo_unitario'],p)) for p in produtos]
sellers=[dict(vendedor_id=i,vendedor=n) for i,n in vendedores]
metas=[]
for ano in [2024,2025]:
 for mes in range(1,13):
  for j,(vid,_) in enumerate(vendedores):
   fator={11:1.7,12:1.45,1:.85}.get(mes,1)
   metas.append(dict(mes=f'{ano}-{mes:02}-01',vendedor_id=vid,meta_receita=round(67000*(1.22 if ano==2025 else 1)*fator*(1+j*.025),2)))
datas=[dict(data=d.isoformat(),ano=d.year,mes=d.month,ano_mes=d.strftime('%Y-%m'),dia=d.day) for d in dias]
tables={'vendas':rows,'produtos':products,'clientes':clientes,'vendedores':sellers,'metas':metas,'calendario':datas}
for nome,table in tables.items():
 with (DATA/f'{nome}.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=table[0].keys()); w.writeheader(); w.writerows(table)
payload={**tables,'descricao':'Dados inteiramente fictícios. Gerador reproduzível com semente 42. Período: janeiro de 2024 a dezembro de 2025.'}
(DATA/'base.json').write_text(json.dumps(payload,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
(ROOT/'base.js').write_text('window.NEXA_DATA='+json.dumps(payload,ensure_ascii=False,separators=(',',':'))+';',encoding='utf-8')
assert len(rows)==10000 and len({x['venda_id'] for x in rows})==10000
assert all(round(x['receita_liquida']-x['custo_produtos']-x['lucro_bruto'],2)==0 for x in rows)
assert all(x['produto_id'] in {p['produto_id'] for p in products} for x in rows)
print(json.dumps({'vendas':len(rows),'unidades':sum(x['quantidade'] for x in rows),'receita':round(sum(x['receita_liquida'] for x in rows),2),'periodo':[rows[0]['data'],rows[-1]['data']]},ensure_ascii=False))
