import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np
import pandas as pd

# 1. Dados estruturados
dados_revistas = {
    "Revista Brasileira da EPT": 8,
    "EaD & Tecnologias Digitais na Educação": 4,
    "Interfaces Científicas - Educação": 3,
    "Research Society and Development": 3,
    "Dialogia": 2,
    "Educação Profissional e Tecnológica em Revista": 2,
    "Educitec": 2,
    "RENOTE": 2,
    "Revista Destaques Acadêmicos": 2,
    "Revista Thema": 2,
    "#Tear": 2,
    "REAMEC": 2,
    "Revista Brasileira de Aprendizagem Aberta e a Distância": 2,
    "Outras (1 ocorrência cada)": 45,
}

dados_autores = {
    "Marcus T. F. Pinheiro, et al.": 2,
    "Lianza Rossella C. L. Lemes & Luis A. S. Domingues": 2,
    "Gilberto Lacerda Santos": 2,
    "Admilson Eustaquio Prates (e coautores)": 2,
    "Wênia Keila Lima de Sousa (e coautores)": 2,
    "Iasmim Ferreira da Silva (e coautores)": 2,
    "José Ricardo S. Mafra & Leticia S. Silva": 2,
    "Luiz Gustavo S. B. Andrade (e coautores)": 2,
    "Salete Valer (e coautores)": 2,
    "Outros autores (1 ocorrência)": 34,
}

dados_anos = {
    "2013": 2,
    "2015": 1,
    "2016": 2,
    "2017": 4,
    "2018": 3,
    "2019": 6,
    "2020": 12,
    "2021": 11,
    "2022": 15,
    "2023": 10,
    "2024": 19,
}


# Função auxiliar para gerar tons de verde com base na intensidade dos valores
def obter_tons_verde(valores):
    # Definindo a cor base verde-escura e verde-clara
    verde_escuro = np.array(mcolors.to_rgb("#0F5132"))  # Verde floresta escuro
    verde_claro = np.array(mcolors.to_rgb("#D1E7DD"))  # Verde bem clarinho

    valores_array = np.array(valores)
    min_val, max_val = valores_array.min(), valores_array.max()

    # Evita divisão por zero se todos os valores forem iguais
    if max_val == min_val:
        return [mcolors.to_hex(verde_escuro) for _ in valores]

    cores = []
    for val in valores_array:
        # Normaliza o valor entre 0 e 1 (quanto maior o valor, mais próximo de 1)
        fator = (val - min_val) / (max_val - min_val)
        # Interpolação linear entre o verde claro e o verde escuro
        cor_rgb = verde_claro + (verde_escuro - verde_claro) * fator
        cores.append(mcolors.to_hex(cor_rgb))
    return cores


# Definindo estilo limpo para os gráficos
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")

# ==========================================
# GRÁFICO 1: REVISTAS
# ==========================================
df_revistas = pd.DataFrame(list(dados_revistas.items()), columns=["Revista", "Ocorrências"]).sort_values(
    by="Ocorrências", ascending=True
)
cores_revistas = obter_tons_verde(df_revistas["Ocorrências"])

fig, ax = plt.subplots(figsize=(10, 8))
ax.barh(df_revistas["Revista"], df_revistas["Ocorrências"], color=cores_revistas, edgecolor="#0F5132", height=0.7)
ax.set_title("Ocorrências por Revista / Periódico", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Quantidade de Artigos")

# Adiciona os números no final de cada barra
for index, value in enumerate(df_revistas["Ocorrências"]):
    ax.text(value + 0.3, index, str(value), va="center", fontsize=10, fontweight="bold")

plt.tight_layout()
plt.savefig("1_grafico_revistas.png", dpi=300)
plt.close()
print("1. Imagem '1_grafico_revistas.png' gerada!")

# ==========================================
# GRÁFICO 2: AUTORES
# ==========================================
df_autores = pd.DataFrame(list(dados_autores.items()), columns=["Autor", "Ocorrências"]).sort_values(
    by="Ocorrências", ascending=True
)
cores_autores = obter_tons_verde(df_autores["Ocorrências"])

fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df_autores["Autor"], df_autores["Ocorrências"], color=cores_autores, edgecolor="#0F5132", height=0.6)
ax.set_title("Ocorrências por Autor(es) (Principais)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Quantidade de Artigos")

for index, value in enumerate(df_autores["Ocorrências"]):
    ax.text(value + 0.2, index, str(value), va="center", fontsize=10, fontweight="bold")

plt.tight_layout()
plt.savefig("2_grafico_autores.png", dpi=300)
plt.close()
print("2. Imagem '2_grafico_autores.png' gerada!")

# ==========================================
# GRÁFICO 3: ANOS
# ==========================================
df_anos = pd.DataFrame(list(dados_anos.items()), columns=["Ano", "Ocorrências"])
cores_anos = obter_tons_verde(df_anos["Ocorrências"])

fig, ax = plt.subplots(figsize=(10, 5))
# Como é um gráfico de evolução temporal, barras verticais mostram bem o gradiente de cores
barras = ax.bar(df_anos["Ano"], df_anos["Ocorrências"], color=cores_anos, edgecolor="#0F5132", width=0.6)

# Adiciona uma linha suave conectando os pontos no topo das barras
ax.plot(df_anos["Ano"], df_anos["Ocorrências"], color="#0F5132", linestyle="--", linewidth=1.5, alpha=0.7)

ax.set_title("Evolução Temporal das Publicações (Anos)", fontsize=14, fontweight="bold", pad=15)
ax.set_ylabel("Quantidade de Artigos")
ax.set_xlabel("Ano")

for i, txt in enumerate(df_anos["Ocorrências"]):
    ax.annotate(
        str(txt),
        (df_anos["Ano"].iloc[i], df_anos["Ocorrências"].iloc[i] + 0.4),
        ha="center",
        fontsize=10,
        fontweight="bold",
    )

plt.tight_layout()
plt.savefig("3_grafico_anos.png", dpi=300)
plt.close()
print("3. Imagem '3_grafico_anos.png' gerada!")
