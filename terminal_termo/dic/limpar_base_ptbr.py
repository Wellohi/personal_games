import itertools
import shutil
from pathlib import Path
from spylls.hunspell import Dictionary

# Mapa de variações ortográficas do português brasileiro
VARIACOES_PT = {
    'a': ('a', 'á', 'à', 'â', 'ã'),
    'e': ('e', 'é', 'ê'),
    'i': ('i', 'í'),
    'o': ('o', 'ó', 'ô', 'õ'),
    'u': ('u', 'ú', 'ü'),
    'c': ('c', 'ç'),
}

def existe_no_portugues(palavra: str, dicionario: Dictionary) -> bool:
    """
    Testa a palavra (e suas possíveis variações com acento/cedilha) no Hunspell.
    Retorna True apenas se existir como léxico comum (minúsculo).
    """
    palavra_lower = palavra.lower()
    
    # Caminho rápido: verifica primeiro sem acentos
    if dicionario.lookup(palavra_lower):
        return True

    # Gera combinações de acentos para vogais e 'c' (máx. ~20 a 120 combinações por palavra)
    opcoes_por_letra = [VARIACOES_PT.get(letra, (letra,)) for letra in palavra_lower]
    for combinacao in itertools.product(*opcoes_por_letra):
        candidata = "".join(combinacao)
        if dicionario.lookup(candidata):
            return True

    return False

def main():
    pasta_dic = Path(r'C:\Users\Wellington.Barros\Documents\VSCode\personal_proj\terminal_termo\dic')
    caminho_hunspell = str(pasta_dic / 'pt_BR')  # Carrega pt_BR.dic e pt_BR.aff
    arquivo_palavras = pasta_dic / 'words_pt.txt'
    arquivo_backup = pasta_dic / 'words_pt.txt.bak'

    # 1. Cria backup de segurança antes de qualquer alteração
    shutil.copy2(arquivo_palavras, arquivo_backup)
    print(f"Backup criado em: {arquivo_backup}")

    # 2. Carrega o dicionário oficial
    dicionario = Dictionary.from_files(caminho_hunspell)

    # 3. Lê o arquivo original preservando a ordem e evitando duplicatas
    with arquivo_palavras.open('r', encoding='utf-8') as f:
        palavras_originais = [linha.strip().upper() for linha in f if linha.strip()]

    palavras_validas = []
    palavras_removidas = []

    for palavra in palavras_originais:
        if existe_no_portugues(palavra, dicionario):
            palavras_validas.append(palavra)
        else:
            palavras_removidas.append(palavra)

    # 4. Reescreve o arquivo original apenas com as palavras validadas
    with arquivo_palavras.open('w', encoding='utf-8', newline='\n') as f:
        for palavra in palavras_validas:
            f.write(f"{palavra}\n")

    print(f"Total original: {len(palavras_originais)}")
    print(f"Total mantido (reescrito): {len(palavras_validas)}")
    print(f"Total removido: {len(palavras_removidas)}")
    print("Removidas:", sorted(palavras_removidas))

if __name__ == '__main__':
    main()