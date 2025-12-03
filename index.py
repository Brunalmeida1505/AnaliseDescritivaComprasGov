import requests
import pandas as pd
import re
import time
import os
import seaborn as sns
import json
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

pd.options.display.float_format = '{:,.2f}'.format

base = r"C:\Users\bruna.malmeida\Documents\Python\Compras Governo Federal"


def somente_numeros(valor):
    if valor is None:
        return None
    return re.sub(r'\D', '', str(valor))

headers = {"accept": "*/*"}

fornecedor_url = "https://dadosabertos.compras.gov.br/modulo-fornecedor/1_consultarFornecedor"

todos_fornecedores = []

for pagina in range(1,101):
    params = {
        "pagina": pagina,
        "tamanhoPagina":500,
        "ativo":True
    }

    resp = requests.get(fornecedor_url, headers=headers, params=params)
    if resp.status_code != 200:
        print(f"Erro contratos {resp.status_code}:{resp.text}")
    dados = resp.json()
    resultado = dados.get("resultado", [])
    if not resultado:
            break
    
    fornecedor_cnpj = [c for c in resultado if c.get("cnpj") and len(somente_numeros(c.get("cnpj"))) == 14]
    todos_fornecedores.extend(fornecedor_cnpj)
    print(f"Fornecedores: página {pagina} carregada, {len(fornecedor_cnpj)} fornecedores com CNPJ")
    pagina +=1
    time.sleep(0.3)

print(f"Total de fornecedores: {len(todos_fornecedores)}")

df_fornecedores = pd.DataFrame(todos_fornecedores)


contratos_url = "https://dadosabertos.compras.gov.br/modulo-contratos/1_consultarContratos"

todos_contratos = []
# pagina  = 1
# while True:
for pagina in range(1,201):
    params = {
        "pagina": pagina,
        "tamanhoPagina":500,
        "dataVigenciaInicialMin":"2025-01-01",
        "dataVigenciaInicialMax":"2025-12-31"
    }

    resp = requests.get(contratos_url, headers=headers, params=params)
    if resp.status_code != 200:
        print(f"Erro contratos {resp.status_code}:{resp.text}")
    dados = resp.json()
    resultado = dados.get("resultado", [])
    if not resultado:
            break

    contratos_cnpj = [c for c in resultado if c.get("niFornecedor") and len(somente_numeros(c.get("niFornecedor"))) == 14]
    todos_contratos.extend(contratos_cnpj)
    print(f"Ano 2025: página {pagina} carregada, {len(contratos_cnpj)} contratos com CNPJ")
    pagina +=1
    time.sleep(0.3)

print(f"Total de contratos: {len(todos_contratos)}")
        
df_contratos = pd.DataFrame(todos_contratos)


df = pd.merge(df_fornecedores, df_contratos, left_on='cnpj', right_on='niFornecedor', how='left')

if df.empty:
     print("Nenhum fornecedor encontrado")
else:
    excluir_colunas = [
        "cpf",
        "codigoCnae",
        "naturezaJuridicaId",
        "porteEmpresaId",
        "codigoUnidadeGestoraOrigemContrato",
        "nomeUnidadeGestoraOrigemContrato",
        "codigoUnidadeRealizadoraCompra",
        "nomeUnidadeRealizadoraCompra",
        "codigoModalidadeCompra",
        "codigoTipo",
        "nomeTipo",
        "codigoCategoria",
        "codigoSubcategoria",
        "nomeSubcategoria",
        "processo",
        "informacoesComplementares",
        "totalDespesasAcessorias",
        "dataHoraInclusao",
        "numeroControlePncpContrato",
        "idCompra",
        "dataHoraExclusao",
        "contratoExcluido",
        "unidadesRequisitantes"
    ]

    df = df.drop(columns=excluir_colunas, errors="ignore")

    mapeamento_regioes = {
    'AC': 'Norte', 'AL': 'Nordeste', 'AM': 'Norte', 'AP': 'Norte', 'BA': 'Nordeste', 'CE': 'Nordeste',
    'DF': 'Centro-Oeste', 'ES': 'Sudeste', 'GO': 'Centro-Oeste', 'MA': 'Nordeste', 'MG': 'Sudeste',
    'MS': 'Centro-Oeste', 'MT': 'Centro-Oeste', 'PA': 'Norte', 'PB': 'Nordeste', 'PE': 'Nordeste',
    'PI': 'Nordeste', 'PR': 'Sul', 'RJ': 'Sudeste', 'RN': 'Nordeste', 'RO': 'Norte', 'RR': 'Norte',
    'RS': 'Sul', 'SC': 'Sul', 'SE': 'Nordeste', 'SP': 'Sudeste', 'TO': 'Norte'
    }

    df['Regiao'] = df['ufSigla'].map(mapeamento_regioes)
    #Distribuição Geografica
    fornecedor_por_regiao = (df['Regiao'].value_counts().reset_index(name='quantidade')).rename(columns={'index':'Regiao'}).sort_values('quantidade', ascending=False)
    fornecedor_por_estado = df["ufSigla"].value_counts()
    fornecedor_menos_estado = df["ufSigla"].value_counts().tail(10)
    fornecedor_por_municipio = df["nomeMunicipio"].value_counts().head(10)
    fornecedor_menos_municipio = df["nomeMunicipio"].value_counts().tail(10)
    fornecedor_municipio_Go = (df[df['ufSigla'] == 'GO'].groupby('nomeMunicipio').size().reset_index(name='quantidade')).sort_values('quantidade', ascending=False).head(10)
    proporcao_uf = df['ufSigla'].value_counts(normalize=True)
    porcentagens_uf = proporcao_uf*100
    porcentagem_go = porcentagens_uf.get('GO',0)
    ###FILTRANDO FORNECEDORES COM MAIS DE 1 CONTRATO
    contratos_fornecedor = df.groupby('niFornecedor')['numeroContrato'].count().reset_index(name='qtd_contratos')
    fornecedores_com_mais1 = contratos_fornecedor[contratos_fornecedor['qtd_contratos']>1]
    ###FIM
    fornecedorAtivo_comVendas = fornecedores_com_mais1.sort_values('qtd_contratos', ascending=False).head(10)
    fornecedorAtivo_comVendas =(df[df['niFornecedor'].isin(fornecedorAtivo_comVendas['niFornecedor'])].groupby('niFornecedor').agg(qtd_contratos=('numeroContrato', 'count'), ufSigla=('ufSigla', 'first')).reset_index())
    #ATIVIDADE ECONOMICA
    fornecedor_por_atividade = df.groupby('nomeCnae')['nomeCnae'].value_counts().head(10)
    fornecedor_menos_atividade = df['nomeCnae'].value_counts().tail(10)
    #PORTE DA EMPRESA
    fornecedor_porte = df['porteEmpresaNome'].value_counts()
    #TIPO DE COMPRA
    qtd_compra_por_modalidade = (df['nomeModalidadeCompra'].value_counts().reset_index(name='quantidade')).rename(columns={'index':'Tipo de Compra'}).sort_values('quantidade', ascending=False)


    arquivo_analise = os.path.join(base, "analise_descritiva_fornecedores.md")
    with open(arquivo_analise, "w", encoding="utf-8") as f:
        f.write("--------- Análise Fornecedores do Governo Federal ---------\n\n"
        
        "##BASE DE DADOS \n" \
        "|Compras Públicas do Governo Federal|\n" \
        f"|Fornecedores ativos |\n" \
        f"|Foram carregados contratos de 2025 para auxiliar nas análises|\n\n" \
        "###ANÁLISE DESCRITIVA DOS DADOS \n\n")

     
        f.write("----DISTRIBUIÇÃO GEOGRAFICA----\n")
        f.write(" -------Total de Fornecedores por Região-------\n ")
        f.write(fornecedor_por_regiao.to_string(index=False) + "\n\n")
        f.write("![Histograma Fornecedores por Região](fornecedores_regiao.png)\n\n")
        f.write(" -------Quantidade de Fornecedores por Estado------ \n")
        f.write(fornecedor_por_estado.to_string() + "\n\n")
        f.write(" -------Os 10 Munícipios com Mais Fornecedores-------\n ")
        f.write(fornecedor_por_municipio.to_string() + "\n\n")
        f.write(" -------Os 10 Munícipios com Menos Fornecedores-------\n ")
        f.write(fornecedor_menos_municipio.to_string() + "\n\n")
        f.write(" -------Os 10 Municipios do Estado de Goiás com Mais Contratos-------\n ")
        f.write("![Histograma Fornecedores por Munícipios do Estado de Goiás](fornecedores_go.png)\n\n")
        f.write(fornecedor_municipio_Go.to_string() + "\n\n")
        f.write("--------Porcentagem de fornecedores em Goiás--------\n")
        f.write(f"{porcentagem_go:,.2f}%".replace("%", "%").replace("%", "%") + "\n\n")
        f.write(" -------CNPJ e Estado dos Fornecedores com mais de 1 Venda-------\n ")
        f.write("O intuito dessa análise e identificar em quais estados o governo costuma fazer recompra.\n")
        f.write(fornecedorAtivo_comVendas.to_string() + "\n\n")

        f.write("-----ATIVIDADE ECÔNOMICA-----\n")
        f.write(" -------As 10 Atividades Ecônomicas dos Fornecedores com Mais Contratos-------\n ")
        f.write(fornecedor_por_atividade.sort_values(ascending=False).to_string() + "\n\n")
        f.write(" -------As 10 Atividades Ecônomicas dos Fornecedores com Menos Contratos-------\n ")
        f.write(fornecedor_menos_atividade.sort_values(ascending=False).to_string() + "\n\n")

        f.write("------PORTE DA EMPRESA-----\n")
        f.write(" -------Quantidade de Fornecedores por Porte da Empresa-------\n ")
        f.write(fornecedor_porte.sort_values(ascending=False).to_string() + "\n\n")

        f.write("-----TIPO DE COMPRA-----\n")
        f.write(" -------Quantidade de Fornecedores por Modalidades de Compras------\n")
        f.write(qtd_compra_por_modalidade.to_string() + "\n\n")
        f.write("![Histograma Fornecedores por Tipo de Compra](fornecedores_tipodecompra.png)\n\n")

    #GRAFICOS MUNICIPIO DE GOIAS
    plt.figure(figsize=(12, 6))  
    ax = sns.barplot(
        data=fornecedor_municipio_Go,
        x='nomeMunicipio',
        y='quantidade',
        color="#0ee46e"
    )
    for p in ax.patches:
        ax.annotate(
            f'{int(p.get_height())}',                
            (p.get_x() + p.get_width() / 2, p.get_height()),  
            ha='center', va='bottom',                
            fontsize=10
        )
    plt.xticks(rotation=90)  
    plt.title('Total de Fornecedores por Município em Goiás')
    plt.xlabel('Município')
    plt.ylabel('Quantidade de Fornecedores')
    plt.tight_layout()   
    plt.savefig("fornecedores_go.png", dpi=300)   
    plt.show()

    #GRAFICO POR REGIAO
    plt.figure(figsize=(8, 6)) 
    ax = sns.barplot(
        data=fornecedor_por_regiao,
        x='Regiao',
        y='quantidade',
        color='#1f77b4'
    )
    for p in ax.patches:
        ax.annotate(
            f'{int(p.get_height())}',               
            (p.get_x() + p.get_width() / 2, p.get_height()), 
            ha='center', va='bottom',               
            fontsize=10
        )
    plt.xticks(rotation=90)  
    plt.title('Total de Fornecedores por Região')
    plt.xlabel('Região')
    plt.ylabel('Quantidade de Fornecedores')
    plt.tight_layout() 
    plt.savefig("fornecedores_regiao.png", dpi=300)      
    plt.show()


    #GRAFICO TIPO DE COMPRA
    plt.figure(figsize=(8, 6)) 
    ax = sns.barplot(
        data=qtd_compra_por_modalidade,
        x='nomeModalidadeCompra',
        y='quantidade',
        color="#f80e0e"
    )
    for p in ax.patches:
        ax.annotate(
            f'{int(p.get_height())}',              
            (p.get_x() + p.get_width() / 2, p.get_height()), 
            ha='center', va='bottom',             
            fontsize=10
        )
    plt.xticks(rotation=90)
    plt.title('Total de Fornecedores por Tipo de Compra')
    plt.xlabel('Tipo de Compra')
    plt.ylabel('Quantidade de Fornecedores')
    plt.tight_layout()     
    plt.savefig("fornecedores_tipodecompra.png", dpi=300)
    plt.show()