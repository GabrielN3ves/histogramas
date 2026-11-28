
import matplotlib.pyplot as plt
import os

def calcular_frequencias(nome_arquivo):
    frequencias = {}

    # Lê o arquivo em modo binário
    with open(nome_arquivo, "rb") as arquivo:
        conteudo = arquivo.read()

    # Conta a ocorrência de cada byte (0 a 255)
    for byte in conteudo:
        frequencias[byte] = frequencias.get(byte, 0) + 1

    return frequencias


def gerar_histograma_individual(nome_arquivo, frequencias, cor):
    tamanho = os.path.getsize(nome_arquivo)

    bytes_lista = list(range(256))
    valores = [frequencias.get(byte, 0) for byte in bytes_lista]

    plt.figure(figsize=(16, 7))

    plt.bar(
        bytes_lista,
        valores,
        color=cor,
        alpha=0.8
    )

    plt.xlabel("Byte (valor de 0 a 255)")
    plt.ylabel("Frequência")
    plt.title(
        f"Histograma de Frequência de Bytes\n"
        f"Arquivo: {nome_arquivo} | Tamanho: {tamanho:,} bytes"
    )

    plt.xticks(range(0, 256, 8))
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()

    nome_saida = nome_arquivo + "_histograma.png"

    plt.savefig(nome_saida, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Imagem gerada: {nome_saida}")


def gerar_histograma_comparativo(
    arquivo_png,
    arquivo_bmp,
    freq_png,
    freq_bmp
):
    tamanho_png = os.path.getsize(arquivo_png)
    tamanho_bmp = os.path.getsize(arquivo_bmp)

    bytes_lista = list(range(256))
    largura = 0.4

    valores_png = [freq_png.get(byte, 0) for byte in bytes_lista]
    valores_bmp = [freq_bmp.get(byte, 0) for byte in bytes_lista]

    posicoes_png = [byte - largura/2 for byte in bytes_lista]
    posicoes_bmp = [byte + largura/2 for byte in bytes_lista]

    plt.figure(figsize=(16, 7))

    plt.bar(
        posicoes_png,
        valores_png,
        width=largura,
        color="royalblue",
        alpha=0.8,
        label=f"{arquivo_png} ({tamanho_png:,} bytes)"
    )

    plt.bar(
        posicoes_bmp,
        valores_bmp,
        width=largura,
        color="tomato",
        alpha=0.8,
        label=f"{arquivo_bmp} ({tamanho_bmp:,} bytes)"
    )

    plt.xlabel("Byte (valor de 0 a 255)")
    plt.ylabel("Frequência")
    plt.title("Comparação das Frequências de Bytes: PNG vs BMP")

    plt.xticks(range(0, 256, 8))
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    informacoes = (
        f"Arquivo PNG: {arquivo_png}\n"
        f"Tamanho: {tamanho_png:,} bytes\n\n"
        f"Arquivo BMP: {arquivo_bmp}\n"
        f"Tamanho: {tamanho_bmp:,} bytes"
    )

    plt.gcf().text(
        0.02, 0.96,
        informacoes,
        fontsize=9,
        verticalalignment="top",
        bbox=dict(facecolor="white", alpha=0.8, edgecolor="gray")
    )

    plt.tight_layout(rect=[0, 0, 1, 0.88])

    plt.savefig(
        "histograma_comparativo.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("Imagem gerada: histograma_comparativo.png")


# ==========================================
# ARQUIVOS DE ENTRADA
# ==========================================

arquivo_png = "desenho.png"
arquivo_bmp = "desenho.bmp"


# ==========================================
# LEITURA E CÁLCULO DAS FREQUÊNCIAS
# ==========================================

freq_png = calcular_frequencias(arquivo_png)
freq_bmp = calcular_frequencias(arquivo_bmp)


# ==========================================
# GERAÇÃO DOS TRÊS HISTOGRAMAS
# ==========================================

# 1. Histograma individual PNG
gerar_histograma_individual(
    arquivo_png,
    freq_png,
    "royalblue"
)

# 2. Histograma individual BMP
gerar_histograma_individual(
    arquivo_bmp,
    freq_bmp,
    "tomato"
)

# 3. Histograma comparativo PNG x BMP
gerar_histograma_comparativo(
    arquivo_png,
    arquivo_bmp,
    freq_png,
    freq_bmp
)

print("\nTodos os histogramas foram gerados!")
