import unicodedata

def normalizar_palavra(texto: str) -> str:
    """Remove acentos, cedilha e converte para maiúsculas (padrão ASCII)."""
    nfkd = unicodedata.normalize('NFKD', texto.strip())
    sem_acento = "".join([c for c in nfkd if not unicodedata.combining(c)])
    return sem_acento.upper()

def carregar_lexico_oficial(caminho_dic: str) -> set:
    """Carrega radicais do Hunspell pt_BR.dic em latin-1 ignorando nomes próprios."""
    palavras_validas = set()
    with open(caminho_dic, 'r', encoding='latin-1') as f:
        next(f)  # Pula a primeira linha (contagem total de entradas do .dic)
        for linha in f:
            termo = linha.split('/')[0].strip()
            if termo and termo[0].islower() and len(termo) == 5 and termo.isalpha():
                palavras_validas.add(normalizar_palavra(termo))
    return palavras_validas

# Caminhos com prefixo r (raw string)
caminho_dic = r'C:\Users\Wellington.Barros\Documents\VSCode\personal_proj\terminal_termo\dic\pt_BR.dic'
caminho_words = r'C:\Users\Wellington.Barros\Documents\VSCode\personal_proj\terminal_termo\dic\words_pt.txt'

lexico_oficial = carregar_lexico_oficial(caminho_dic)

with open(caminho_words, 'r', encoding='utf-8') as f:
    palavras_arquivo = {linha.strip().upper() for linha in f if linha.strip()}

nao_encontradas = sorted(palavras_arquivo - lexico_oficial)

print(f"Total analisado: {len(palavras_arquivo)}")
print(f"Não encontradas (radicais): {len(nao_encontradas)}")
print("Amostra:", nao_encontradas[:20])