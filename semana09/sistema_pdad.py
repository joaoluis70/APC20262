import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from datetime import datetime

# Carregando a base de moradores
mor = pd.read_csv(
    "dados/moradores.csv",
    sep=";",
    decimal=",",
    encoding="utf-8-sig",
    low_memory=False
)

# Tratamento das variáveis de Saúde

mor["G01"] = mor["G01"].replace(88888, np.nan)
mor["G05"] = mor["G05"].replace(88888, np.nan)


# Carregando as regiões administrativas

dic_ra = pd.read_excel(
    "dados/dicionario_de_variaveis_pdada_2024_público.xlsx",
    sheet_name="anexo_1"
)

# Selecionar somente as localidades do DF
ras_df = dic_ra[
    dic_ra["Valor"].between(5301, 5336)
]

# Criar dicionário: código -> nome da RA
ras_disponiveis = dict(
    zip(ras_df["Valor"], ras_df["Descrição do valor"])
)


#Função para selecionar o tema
def selecionar_tema():
    print("\n===== SELECIONE O TEMA =====")
    print("1.Educação")
    print("2.Saúde")
   
    tema = int(input("\nDigite o número do tema:"))
   
    if tema in temas:
        return tema
    else:
        print("Tema inválido!")
        return None


temas = {
    1: "Educação",
    2: "Saúde",
    }



# Função para calcular os indicadores de Saúde
def calcular_indicadores_saude(ras_escolhidas):

    resultados = []

    for ra in ras_escolhidas:

        # Filtrar moradores da RA selecionada
        dados_ra = mor[mor["localidade"] == ra]

        # Calcular percentual de atendimento em saúde
        dados_g01 = dados_ra.dropna(subset=["G01", "peso_mor"])

        total_g01 = dados_g01["peso_mor"].sum()

        percentual_atendimento = (
            dados_g01.loc[dados_g01["G01"] == 1, "peso_mor"].sum()
            / total_g01
        ) * 100

        # Calcular percentual de moradores com plano de saúde
        dados_g05 = dados_ra.dropna(subset=["G05", "peso_mor"])

        total_g05 = dados_g05["peso_mor"].sum()

        percentual_plano = (
            dados_g05.loc[dados_g05["G05"] == 1, "peso_mor"].sum()
            / total_g05
        ) * 100

        # Guardar os resultados
        resultados.append({
            "Região Administrativa": ras_disponiveis[ra],
            "Moradores entrevistados": len(dados_ra),
            "Respostas válidas G01": len(dados_g01),
            "Atendimento em saúde (%)": percentual_atendimento,
            "Respostas válidas G05": len(dados_g05),
            "Possui plano de saúde (%)": percentual_plano
        })

    tabela = pd.DataFrame(resultados)
    return tabela


# Função para gerar gráfico dos indicadores de Saúde
def gerar_grafico_saude(tabela):

    tabela_plot = tabela.set_index("Região Administrativa")

    tabela_plot[
        ["Atendimento em saúde (%)", "Possui plano de saúde (%)"]
    ].plot(kind="bar", figsize=(10, 6))

    plt.title("Comparação dos Indicadores de Saúde - PDAD 2024")
    plt.xlabel("Região Administrativa")
    plt.ylabel("Percentual (%)")
    plt.ylim(0, 100)
    plt.xticks(rotation=45, ha="right")
    plt.legend(title="Indicadores")
    plt.tight_layout()

    plt.savefig("grafico_saude.png", dpi=300, bbox_inches="tight")

    plt.show()


# Função para gerar gráfico dos indicadores de Educação
def gerar_grafico_educacao(tabela):

    tabela_plot = tabela.set_index("Região Administrativa")

    colunas = [
        coluna for coluna in tabela_plot.columns
        if coluna.endswith("(%)")
    ]

    tabela_plot[colunas].T.plot(
        kind="bar",
        figsize=(12, 7)
    )

    plt.title("Distribuição da Escolaridade por RA - PDAD 2024")
    plt.xlabel("Nível de escolaridade")
    plt.ylabel("Percentual (%)")
    plt.xticks(rotation=45, ha="right")
    plt.legend(title="Regiões Administrativas")
    plt.tight_layout()

    plt.savefig("grafico_educacao.png", dpi=300, bbox_inches="tight")

    plt.show()


# Função para gerar o relatório em PDF
def gerar_relatorio_pdf(tabela, tema, nome_grafico):

    nome_arquivo = f"relatorio_pdad_{tema.lower()}.pdf"

    documento = SimpleDocTemplate(
        nome_arquivo,
        pagesize=landscape(A4),
        rightMargin=1.5*cm,
        leftMargin=1.5*cm,
        topMargin=1.5*cm,
        bottomMargin=1.5*cm
    )

    estilos = getSampleStyleSheet()
    conteudo = []

    # Identificação do relatório
    conteudo.append(
        Paragraph("Sistema Comparativo PDAD 2024", estilos["Title"])
    )

    conteudo.append(Spacer(1, 12))

    conteudo.append(
        Paragraph("Autor: [JoÃO Luis S. Nascimento]", estilos["Normal"])
    )

    conteudo.append(
        Paragraph("Data de desenvolvimento: dezembro de 2026", estilos["Normal"])
    )

    conteudo.append(
        Paragraph(
            "Data de execução: " + datetime.now().strftime("%d/%m/%Y %H:%M"),
            estilos["Normal"]
        )
    )

    conteudo.append(Spacer(1, 20))

    conteudo.append(
        Paragraph("Tema analisado: " + tema, estilos["Heading2"])
    )

    conteudo.append(Spacer(1, 12))

    # Inserir tabela de indicadores
    dados_tabela = [tabela.columns.tolist()] + tabela.round(2).values.tolist()

    tabela_pdf = Table(
    dados_tabela,
    repeatRows=1,
    hAlign="CENTER"
)

    tabela_pdf.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))

    conteudo.append(tabela_pdf)

    conteudo.append(Spacer(1, 20))

    # Inserir gráfico
    conteudo.append(
        Image(nome_grafico, width=22*cm, height=12*cm)
    )

    documento.build(conteudo)

    print("\nRelatório gerado:", nome_arquivo)


# Função para calcular os indicadores de Educação
def calcular_indicadores_educacao(ras_escolhidas):

    resultados = []

    niveis_escolaridade = {
        1: "Sem instrução",
        2: "Fundamental incompleto",
        3: "Fundamental completo",
        4: "Médio incompleto",
        5: "Médio completo",
        6: "Superior incompleto",
        7: "Superior completo",
        8: "Sem classificação"
    }

    for ra in ras_escolhidas:

        # Filtrar moradores da RA selecionada
        dados_ra = mor[mor["localidade"] == ra]

        # Manter apenas respostas válidas
        dados_validos = dados_ra.dropna(
            subset=["escolaridade", "peso_mor"]
        )

        dados_validos = dados_validos[
            dados_validos["escolaridade"].isin(niveis_escolaridade)
        ]

        total_peso = dados_validos["peso_mor"].sum()

        # Calcular percentual de cada nível de escolaridade
        resultado_ra = {
            "Região Administrativa": ras_disponiveis[ra],
            "Moradores entrevistados": len(dados_ra),
            "Respostas válidas": len(dados_validos)
        }

        for codigo, nivel in niveis_escolaridade.items():

            peso_nivel = dados_validos.loc[
                dados_validos["escolaridade"] == codigo,
                "peso_mor"
            ].sum()

            percentual = (peso_nivel / total_peso) * 100

            resultado_ra[nivel + " (%)"] = percentual

        resultados.append(resultado_ra)

    tabela = pd.DataFrame(resultados)

    return tabela


# Função para selecionar as RAs pelo nome
def selecionar_ras():

    while True:

        ras_escolhidas = []

        print("\n===== REGIÕES ADMINISTRATIVAS =====")

        for nome in ras_disponiveis.values():
            print("-", nome)

        print("\nDigite 'fim' quando terminar.")

        while True:

            entrada = input("\nDigite o nome da RA: ").strip()

            if entrada.lower() == "fim":
                break

            # Procurar a RA pelo nome
            codigo_encontrado = None

            for codigo, nome in ras_disponiveis.items():

                if entrada.lower() == nome.lower():
                    codigo_encontrado = codigo
                    break

            if codigo_encontrado is None:
                print("Nome de RA não encontrado!")
                continue

            if codigo_encontrado in ras_escolhidas:
                print("Essa RA já foi selecionada!")
                continue

            ras_escolhidas.append(codigo_encontrado)

            print("RA adicionada:", ras_disponiveis[codigo_encontrado])

        if len(ras_escolhidas) >= 2:
            return ras_escolhidas

        else:
            print("\nVocê precisa selecionar pelo menos duas RAs!")
            print("Tente novamente.")


# ==========================================
# ETAPA 1 - MENU PRINCIPAL
# ==========================================

tema_escolhido = None
ras_escolhidas = []
opcao = 0

while opcao != 4:
   
    print("\n===== SISTEMA COMPARATIVO PDAD 2024 =====")
   
    print("\n1.Selecione o tema.")
    print("2.Selecione as regiões administrativas que serão trabalhadas.")
    print("3.Imprimir o relatório comparativo das regiões administrativas.")
    print("4. Sair do sistema.")

    opcao = int(input("\nDigite o número da opção desejada: "))

    if opcao == 1:
        print("Você escolheu selecionar tema.")
        tema_escolhido = selecionar_tema()
        if tema_escolhido is not None:
            print("Tema selecionado:", temas[tema_escolhido])

    elif opcao == 2:
        print("Você escolheu selecionar as RAs.")

        ras_escolhidas = selecionar_ras()

        print("\nRAs selecionadas:")

        for codigo in ras_escolhidas:
            print(codigo, "-", ras_disponiveis[codigo])

    elif opcao == 3:
        print("Você escolheu gerar o relatório.")

        if tema_escolhido is None:
            print("Primeiro, selecione um tema!")

        elif len(ras_escolhidas) < 2:
            print("Selecione pelo menos duas RAs!")

        elif tema_escolhido == 1:
            tabela_educacao = calcular_indicadores_educacao(ras_escolhidas)

            print("\n===== COMPARAÇÃO DOS INDICADORES DE EDUCAÇÃO =====")
            print(tabela_educacao.round(2).to_string(index=False))
            
            gerar_grafico_educacao(tabela_educacao)
            
            gerar_relatorio_pdf(
                tabela_educacao,
                "Educação",
                "grafico_educacao.png"
            )

        elif tema_escolhido == 2:
            tabela_saude = calcular_indicadores_saude(ras_escolhidas)

            print("\n===== COMPARAÇÃO DOS INDICADORES DE SAÚDE =====")
            print(tabela_saude.round(2).to_string(index=False))

            gerar_grafico_saude(tabela_saude)
            
            gerar_relatorio_pdf(
                tabela_saude,
                "Saúde",
                "grafico_saude.png"
            )

    elif opcao == 4:
        print("Encerrando o sistema...")

    else:
        print("Opção inválida.")
        


    