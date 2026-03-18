import csv
import re
import json
from typing import List, Dict, Optional

# Configurações de arquivos de entrada e saída
INPUT_FILE: str = "contacts.csv"
OUTPUT_FILE: str = "contacts_modified.csv"
OUTPUT_JSON: str = "contacts_view.json"
CODIGO_OPERADORA_ANTIGO: str = "015"
CODIGO_OPERADORA_NOVO: str = "021"

def replace_prefix(phone_token: str) -> str:
    """
    Substitui o prefixo '015' por '021' em uma string de telefone.

    Args:
        phone_token (str): O número de telefone ou token a ser verificado.

    Returns:
        str: O número com o prefixo atualizado ou o original caso não comece com '015'.
    """
    # Verifica se o token inicia com o padrão de operadora antigo
    if phone_token.startswith(CODIGO_OPERADORA_ANTIGO):
        return CODIGO_OPERADORA_NOVO + phone_token[3:]
    return phone_token

def process_phone_field(field_value: str) -> str:
    """
    Processa um campo que pode conter múltiplos números separados por ' ::: '.
    Aplica replace_prefix em cada token individualmente.

    Args:
        field_value (str): Conteúdo da célula de telefone do CSV.

    Returns:
        str: String formatada com todos os prefixos corrigidos e mantendo o separador.
    """
    separator: str = " ::: "
    # Divide a string em uma lista de números baseada no separador
    tokens: List[str] = field_value.split(separator)
    # Aplica a substituição em cada número da lista
    tokens = [replace_prefix(t) for t in tokens]
    # Reagrupa os números em uma única string
    return separator.join(tokens)

def export_json(rows: List[Dict[str, str]], phone_columns: List[str]) -> None:
    """
    Gera arquivo JSON apenas com nome e telefones de cada contato.
    Ignora contatos sem nenhum telefone preenchido.

    Args:
        rows (List[Dict[str, str]]): Lista de dicionários representando as linhas do CSV.
        phone_columns (List[str]): Lista de nomes das colunas que contêm telefones.

    Returns:
        None
    """
    output: List[Dict] = []
    
    for row in rows:
        # Cria um dicionário apenas com colunas de telefone que possuem valor
        phones: Dict[str, str] = {col: row[col] for col in phone_columns if row[col]}
        
        # Pula o registro se não houver nenhum telefone associado
        if not phones:
            continue
            
        # Constrói o objeto de saída com nome completo e telefones
        output.append({
            "name": " ".join(filter(None, [row.get("First Name"), row.get("Middle Name"), row.get("Last Name")])),
            "phones": phones,
        })

    # Escrita do arquivo JSON formatado
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"JSON gerado. {len(output)} contatos com telefone → {OUTPUT_JSON}")

def main() -> None:
    """
    Função principal que coordena a leitura do CSV, processamento dos dados,
    exportação do CSV modificado e geração do arquivo JSON.
    """
    # Leitura do arquivo original
    with open(INPUT_FILE, newline="", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        fieldnames: Optional[List[str]] = reader.fieldnames

        if not fieldnames:
            return

        # Identifica colunas de telefone usando expressão regular
        phone_columns: List[str] = [col for col in fieldnames if re.match(r"Phone \d+ - Value", col)]

        rows: List[Dict[str, str]] = []
        for row in reader:
            # Itera sobre as colunas de telefone identificadas para aplicar a correção
            for col in phone_columns:
                if row[col]:
                    row[col] = process_phone_field(row[col])
            rows.append(row)

    # Exportação do CSV com os dados modificados
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Concluído. {len(rows)} contatos processados → {OUTPUT_FILE}")

    # Geração do relatório em JSON
    export_json(rows, phone_columns)

if __name__ == "__main__":
    main()