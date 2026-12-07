
# =====================================================
# PROJETO: ANALISE DA PDAD 2024 COM PANDAS
# =====================================================

import pandas as pd
import numpy as np

# =====================================================
# ETAPA 1 - CARREGANDO OS DADOS
# =====================================================

# Base de moradores
mor = pd.read_csv(
    "dados/moradores.csv",
    sep=";",
    decimal=",",
    encoding="utf-8-sig",
    low_memory=False
)

# Base de domicilios
dom = pd.read_csv(
    "dados/domicilios.csv",
    sep=";",
    decimal=",",
    encoding="utf-8-sig",
    low_memory=False
)

# Dicionario de variaveis
dic = pd.read_excel(
    "dados/dicionario_de_variaveis_pdada_2024_público.xlsx"
)


# =====================================================
# ETAPA 2 - INSPECIONANDO OS MORADORES
# =====================================================

print("\n=====================================")
print("DIMENSOES DA BASE")
print("=====================================")

print(mor.shape)

print("\nPRIMEIRAS LINHAS")
print(mor.head())

print("\nINFORMACOES DA BASE")
mor.info()

# Colunas existentes na base
print("\nNOMES DAS COLUNAS")
print(mor.columns.tolist())

# Estatísticas descritivas
print("\nESTATISTICAS DESCRITIVAS")
print(mor.describe())

# Inspecionando a base de domicilios
print("\n=====================================")
print("INSPECAO DA BASE DE DOMICILIOS")
print("=====================================")

print("\nDIMENSOES")
print(dom.shape)

print("\nPRIMEIRAS LINHAS")
print(dom.head())

print("\nINFORMACOES DA BASE")
dom.info()

print("\nNOMES DAS COLUNAS")
print(dom.columns.tolist())


# =====================================================
# ETAPA 3 - INVESTIGANDO OS TIPOS DE DADOS
# =====================================================

print("\n=====================================")
print("TIPOS DE DADOS")
print("=====================================")

# Tipo de cada coluna
print(mor.dtypes)

# Quantidade de colunas por tipo
print("\nQUANTIDADE DE COLUNAS POR TIPO")
print(mor.dtypes.value_counts())

# Quantidade de linhas e colunas
print("\nDIMENSOES DA BASE")
print("Linhas:", mor.shape[0])
print("Colunas:", mor.shape[1])

# Tipos das variaveis E03
print("\nTIPOS DAS VARIAVEIS E03")
print(mor[["E03_1_1", "E03_2_1"]].dtypes)


# =====================================================
# ETAPA 4 - INVESTIGANDO AS VARIAVEIS E03
# =====================================================

# Frequencia dos valores de E03_1_1
print("\nVALORES DA VARIAVEL E03_1_1")
print(
    mor["E03_1_1"]
    .value_counts(dropna=False)
    .head(20)
)

# Frequencia dos valores de E03_2_1
print("\nVALORES DA VARIAVEL E03_2_1")
print(
    mor["E03_2_1"]
    .value_counts(dropna=False)
    .head(20)
)

# Tipos internos dos valores de E03_1_1
print("\nTIPOS INTERNOS DE E03_1_1")
print(mor["E03_1_1"].map(type).value_counts())


# =====================================================
# ETAPA 5 - CONSULTANDO O DICIONARIO
# =====================================================

# Nomes das colunas do dicionario
print("\nCOLUNAS DO DICIONARIO")
print(dic.columns.tolist())

# Procurando as variaveis E03
print("\nVARIAVEIS E03 NO DICIONARIO")

print(
    dic[
        dic["Coluna"].isin(["E03_1_1", "E03_2_1"])
    ]
)

print("\nVARIAVEIS PRINCIPAIS NO DICIONARIO")

variaveis = [
    "localidade",
    "idade_calculada",
    "id_genero",
    "renda_ind",
    "peso_mor"
]

print(dic[dic["Coluna"].isin(variaveis)])

# Buscando variaveis pelo nome no dicionario
print("\nBUSCA NO DICIONARIO")

termos = ["idade", "genero", "renda", "peso"]

for termo in termos:
    print("\nBusca:", termo)

    resultado = dic[
        dic["Coluna"].str.contains(termo, case=False, na=False)
    ]

    print(resultado[["Coluna", "Descrição da coluna"]])
    
# =====================================================
# INVESTIGANDO AS VARIAVEIS NA BASE DE MORADORES
# =====================================================

print("\nVARIAVEIS ENCONTRADAS NA BASE MORADORES")

termos = ["idade", "genero", "renda", "peso"]

for termo in termos:
    print("\nBusca:", termo)

    resultado = [
        coluna for coluna in mor.columns
        if termo in coluna.lower()
    ]

    print(resultado)
    
# =====================================================
# ETAPA 2 - SELECIONANDO E TRATANDO AS VARIAVEIS
# =====================================================

cols = [
    "localidade",
    "idade_calculada",
    "id_genero",
    "escolaridade",
    "renda_ind",
    "peso_mor"
]

m = mor[cols].copy()

# Media da renda antes do tratamento
print("\nRENDA MEDIA ANTES DA LIMPEZA")
print(m["renda_ind"].mean())

# Substituindo codigos especiais por valores ausentes
m["renda_ind"] = m["renda_ind"].replace([99999, 88888], np.nan)

# Contando rendas ausentes
print("\nRENDAS AUSENTES")
print(m["renda_ind"].isna().sum())

# Media da renda depois do tratamento
print("\nRENDA MEDIA DEPOIS DA LIMPEZA")
print(m["renda_ind"].mean())

# TRATAMENTO DA ESCOLARIDADE

escolaridade_nome = {
    1: "Sem instrucao",
    2: "Fundamental incompleto",
    3: "Fundamental completo",
    4: "Medio incompleto",
    5: "Medio completo",
    6: "Superior incompleto",
    7: "Superior completo",
    8: "Sem classificacao"
}

m["escolaridade_txt"] = m["escolaridade"].map(escolaridade_nome)

print("\nESCOLARIDADE")
print(m[["escolaridade", "escolaridade_txt"]].head(10))

# Verificando valores de idade
print("\nVALORES DE IDADE")
print(m["idade_calculada"].value_counts().sort_index())

# Verificando valores de escolaridade
print("\nVALORES DE ESCOLARIDADE")
print(m["escolaridade"].value_counts().sort_index())

# =====================================================
# ETAPA 3 - FILTRANDO OS DADOS
# =====================================================

# Pessoas com 18 anos ou mais
adultos = m[m["idade_calculada"] >= 18]

print("\nTOTAL DE ADULTOS")
print(adultos.shape[0])

print("\nPRIMEIROS REGISTROS DE ADULTOS")
print(adultos.head())

# Investigando os codigos de genero
print("\nDISTRIBUICAO DOS CODIGOS DE GENERO")
print(m["id_genero"].value_counts(dropna=False).sort_index())

# =====================================================
# FILTRANDO MULHERES ADULTAS
# =====================================================

mulheres_adultas = m[
    (m["idade_calculada"] >= 18) &
    (m["id_genero"] == 2)
]

print("\nTOTAL DE MULHERES ADULTAS")
print(mulheres_adultas.shape[0])

print("\nPRIMEIROS REGISTROS DE MULHERES ADULTAS")
print(mulheres_adultas.head())

# =====================================================
# FILTRANDO IDOSOS
# =====================================================

idosos = m[m["idade_calculada"] >= 60]

print("\nTOTAL DE IDOSOS")
print(idosos.shape[0])

print("\nPRIMEIROS REGISTROS DE IDOSOS")
print(idosos.head())

# =====================================================
# ADULTOS COM ENSINO SUPERIOR COMPLETO
# =====================================================

superior_completo = adultos[
    adultos["escolaridade"] == 7
]

print("\nTOTAL DE ADULTOS COM SUPERIOR COMPLETO")
print(superior_completo.shape[0])

print("\nPRIMEIROS REGISTROS")
print(superior_completo.head())

# =====================================================
# COMPARANDO FILTRO COM PANDAS E COM FOR
# =====================================================

idosos_loop = []

for idade in m["idade_calculada"]:
    if idade >= 60:
        idosos_loop.append(idade)

print("\nTOTAL DE IDOSOS USANDO FOR")
print(len(idosos_loop))

print("\nCOMPARACAO DOS RESULTADOS")
print("Filtro Pandas:", idosos.shape[0])
print("Filtro FOR:", len(idosos_loop))

# =====================================================
# ETAPA 4 - AGRUPANDO E CONTANDO
# =====================================================

# Quantidade de adultos por nivel de escolaridade
print("\nADULTOS POR NIVEL DE ESCOLARIDADE")

print(
    adultos["escolaridade_txt"].value_counts()
)

# Renda media por Regiao Administrativa
print("\nRENDA MEDIA POR REGIAO ADMINISTRATIVA")

renda_ra = (
    adultos.groupby("localidade")["renda_ind"]
    .mean()
    .sort_values(ascending=False)
)

print(renda_ra.head(10))

# =====================================================
# MEDIA E MEDIANA POR REGIAO ADMINISTRATIVA
# =====================================================

resumo = adultos.groupby("localidade").agg(
    moradores=("renda_ind", "size"),
    renda_media=("renda_ind", "mean"),
    renda_mediana=("renda_ind", "median")
)

print("\nRESUMO DE RENDA POR REGIAO")
print(resumo.head(10))

# =====================================================
# CRUZAMENTO ENTRE GENERO E ESCOLARIDADE
# =====================================================

print("\nTABELA DE GENERO E ESCOLARIDADE")

tabela_genero = pd.crosstab(
    adultos["id_genero"],
    adultos["escolaridade_txt"]
)

print(tabela_genero.to_string())

# =====================================================
# RENDA MEDIA POR NIVEL DE ESCOLARIDADE
# =====================================================

print("\nRENDA MEDIA POR ESCOLARIDADE")

renda_escolaridade = (
    adultos.groupby("escolaridade_txt")["renda_ind"]
    .mean()
    .sort_values(ascending=False)
)

print(renda_escolaridade)

# =====================================================
# MEDIA E MEDIANA POR ESCOLARIDADE
# =====================================================

resumo_escolaridade = adultos.groupby("escolaridade_txt").agg(
    renda_media=("renda_ind", "mean"),
    renda_mediana=("renda_ind", "median")
)

print("\nMEDIA E MEDIANA POR ESCOLARIDADE")
print(resumo_escolaridade)

print("\nQUANTIDADE DE RENDAS IGUAIS A ZERO POR ESCOLARIDADE")

zeros_escolaridade = (
    adultos.groupby("escolaridade_txt")["renda_ind"]
    .apply(lambda x: (x == 0).sum())
)

print(zeros_escolaridade)

# =====================================================
# ETAPA 5 - UTILIZACAO DOS PESOS AMOSTRAIS
# =====================================================

# Estimativa da populacao total por RA
pop_ra = (
    m.groupby("localidade")["peso_mor"]
    .sum()
)

print("\nPOPULACAO TOTAL ESTIMADA POR RA")
print(pop_ra.sort_values(ascending=False).head(10))

# =====================================================
# RENDA MEDIA PONDERADA POR RA
# =====================================================

# Remover apenas rendas ausentes
adultos_com_renda = adultos.dropna(
    subset=["renda_ind", "peso_mor"]
).copy()

# Multiplicar renda pelo peso amostral
adultos_com_renda["renda_x_peso"] = (
    adultos_com_renda["renda_ind"] *
    adultos_com_renda["peso_mor"]
)

# Somar renda ponderada e pesos por RA
somas_ra = adultos_com_renda.groupby("localidade").agg(
    soma_renda_ponderada=("renda_x_peso", "sum"),
    soma_pesos=("peso_mor", "sum")
)

# Calcular a média ponderada
somas_ra["renda_media_ponderada"] = (
    somas_ra["soma_renda_ponderada"] /
    somas_ra["soma_pesos"]
)

print("\nRENDA MEDIA PONDERADA POR RA")
print(
    somas_ra["renda_media_ponderada"]
    .sort_values(ascending=False)
    .head(10)
)

# =====================================================
# COMPARACAO ENTRE MEDIA SIMPLES E PONDERADA
# =====================================================

comparacao_renda = pd.DataFrame({
    "media_simples": renda_ra,
    "media_ponderada": somas_ra["renda_media_ponderada"]
})

comparacao_renda["diferenca"] = (
    comparacao_renda["media_ponderada"] -
    comparacao_renda["media_simples"]
)

print("\nCOMPARACAO ENTRE MEDIAS POR RA")
print(
    comparacao_renda
    .sort_values("media_ponderada", ascending=False)
    .head(10)
)

# =====================================================
# FUNCAO PARA CALCULAR MEDIA PONDERADA
# =====================================================

def media_ponderada(df, coluna, peso):
    return (
        (df[coluna] * df[peso]).sum() /
        df[peso].sum()
    )


# Aplicar a funcao por RA
renda_ponderada_funcao = (
    adultos_com_renda
    .groupby("localidade")[["renda_ind", "peso_mor"]]
    .apply(
        media_ponderada,
        coluna="renda_ind",
        peso="peso_mor"
    )
)

print("\nRENDA PONDERADA POR RA - USANDO FUNCAO")
print(renda_ponderada_funcao.sort_values(ascending=False).head(10))

# =====================================================
# PERCENTUAL DE ADULTOS COM SUPERIOR COMPLETO
# =====================================================

# Soma dos pesos de todos os adultos
peso_total_adultos = adultos["peso_mor"].sum()

# Soma dos pesos dos adultos com superior completo
peso_superior = adultos[
    adultos["escolaridade"] == 7
]["peso_mor"].sum()

# Calcular percentual estimado
percentual_superior = (
    peso_superior / peso_total_adultos
) * 100

print("\nPERCENTUAL ESTIMADO DE ADULTOS COM SUPERIOR COMPLETO")
print(f"{percentual_superior:.2f}%")

# =====================================================
# ETAPA 6 - JUNCAO DE MORADORES E DOMICILIOS
# =====================================================

# Identificar colunas existentes nas duas tabelas
comum = set(mor.columns) & set(dom.columns)

print("\nCOLUNAS EM COMUM ENTRE MOR E DOM")
print(sorted(comum))

# =====================================================
# INVESTIGAR A CHAVE DE LIGACAO
# =====================================================

# Consultar o dicionario
print("\nSIGNIFICADO DAS COLUNAS EM COMUM")

print(
    dic[dic["Coluna"].isin(comum)][
        ["Coluna", "Descrição da coluna"]
    ].to_string(index=False)
)

# Verificar quantidade de valores unicos em cada coluna
print("\nVALORES UNICOS NA TABELA DE DOMICILIOS")

for coluna in sorted(comum):
    print(
        coluna,
        "- valores unicos:",
        dom[coluna].nunique(),
        "- total de linhas:",
        len(dom)
    )
    
# =====================================================
# VALIDAR A CHAVE A01NFICHA
# =====================================================

CHAVE = "A01nficha"

print("\nVALIDACAO DA CHAVE")

# Verificar valores ausentes
print("Ausentes em mor:", mor[CHAVE].isna().sum())
print("Ausentes em dom:", dom[CHAVE].isna().sum())

# Verificar duplicidades na tabela de domicilios
print("Duplicados em dom:", dom[CHAVE].duplicated().sum())

# Verificar quantas fichas aparecem nas duas tabelas
fichas_em_comum = set(mor[CHAVE]) & set(dom[CHAVE])

print("Fichas em comum:", len(fichas_em_comum))
print("Total de moradores:", len(mor))
print("Total de domicilios:", len(dom))

# =====================================================
# JUNCAO DAS TABELAS
# =====================================================

junto = mor.merge(
    dom,
    on=CHAVE,
    how="left",
    validate="many_to_one"
)

print("\nDIMENSOES APOS A JUNCAO")
print("Moradores:", mor.shape)
print("Domicilios:", dom.shape)
print("Tabela unida:", junto.shape)

# =====================================================
# INVESTIGAR VARIAVEIS DO DOMICILIO
# =====================================================

print("\nBUSCA POR VARIAVEIS DE NUMERO DE PESSOAS")

print([
    coluna for coluna in junto.columns
    if "pessoa" in coluna.lower()
])

# =====================================================
# SIGNIFICADO DAS VARIAVEIS DE PESSOAS
# =====================================================

print("\nDESCRICAO DAS VARIAVEIS")

print(
    dic[dic["Coluna"].isin(["A01npessoas", "A01npessoas13"])][
        ["Coluna", "Descrição da coluna", "Valor", "Descrição do valor"]
    ].to_string(index=False)
)

# =====================================================
# ANALISE DO NUMERO DE PESSOAS POR DOMICILIO
# =====================================================

print("\nDISTRIBUICAO DO NUMERO DE PESSOAS POR DOMICILIO")

print(dom["A01npessoas"].value_counts().sort_index())

print("\nESTATISTICAS DO NUMERO DE PESSOAS")

print(dom["A01npessoas"].describe())

# =====================================================
# MEDIA DE PESSOAS POR DOMICILIO EM CADA RA
# =====================================================

media_pessoas_ra = (
    dom.groupby("localidade")["A01npessoas"]
    .mean()
    .sort_values(ascending=False)
)

print("\nMEDIA DE PESSOAS POR DOMICILIO POR RA")
print(media_pessoas_ra)

# =====================================================
# PERCENTUAL DE ADULTOS COM ENSINO SUPERIOR POR RA
# =====================================================

peso_adultos_ra = adultos.groupby("localidade")["peso_mor"].sum()

peso_superior_ra = (
    adultos[adultos["escolaridade"] == 7]
    .groupby("localidade")["peso_mor"]
    .sum()
)

percentual_superior_ra = (
    peso_superior_ra / peso_adultos_ra
) * 100

print("\nPERCENTUAL DE ADULTOS COM SUPERIOR COMPLETO POR RA")
print(percentual_superior_ra.sort_values(ascending=False))

# =====================================================
# TABELA FINAL DE INDICADORES POR RA
# =====================================================

resultado = pd.DataFrame({
    "populacao_estimada": pop_ra,
    "renda_media_ponderada": somas_ra["renda_media_ponderada"],
    "percentual_superior_completo": percentual_superior_ra
})

resultado = resultado.round(2)

print("\nRESULTADO FINAL POR REGIAO ADMINISTRATIVA")
print(resultado.to_string())

# =====================================================
# ETAPA 6C - FAIXAS DE RENDA
# =====================================================

# Limpar os codigos especiais de renda
junto["renda_ind_limpa"] = junto["renda_ind"].replace(
    [99999, 88888], np.nan
)

# Criar as faixas de renda
junto["faixa_renda"] = pd.cut(
    junto["renda_ind_limpa"],
    bins=[-1, 1000, 3000, 5000, float("inf")],
    labels=[
        "Até R$ 1.000",
        "R$ 1.001 a R$ 3.000",
        "R$ 3.001 a R$ 5.000",
        "Acima de R$ 5.000"
    ]
)

print("\nDISTRIBUICAO POR FAIXA DE RENDA")
print(junto["faixa_renda"].value_counts().sort_index())

# Media de pessoas por domicilio em cada faixa de renda

domicilios_renda = junto.drop_duplicates(
    subset=["A01nficha"]
)

media_domicilio_renda = (
    domicilios_renda.groupby("faixa_renda", observed=False)["A01npessoas"]
    .mean()
)

print("\nMEDIA DE PESSOAS POR DOMICILIO POR FAIXA DE RENDA")
print(media_domicilio_renda.round(2))

# =====================================================
# ETAPA 7A - EXPORTAR RESULTADO PARA EXCEL
# =====================================================

resultado.to_excel("resultado_pdad.xlsx")

print("\nPLANILHA EXPORTADA COM SUCESSO!")