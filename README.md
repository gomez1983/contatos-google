# Atualizador de prefixo de lista de contatos Google Agenda 📞

Desenvolvimento de um script automatizado para processamento e correção de grandes volumes de contatos no padrão do Google Contatos.

## 🚀 Funcionalidades

* **Atualização em Lote**: Substituição automática de prefixos de operadoras (ex: de `015` para `021`) em todos os campos de telefone.
* **Processamento Inteligente**: Capacidade de lidar com múltiplos números dentro de uma única célula, utilizando separadores customizados (` ::: `).
* **Identificação Dinâmica**: Uso de Regex para localizar colunas de telefone, independentemente da quantidade ou posição no arquivo original.
* **Exportação Dupla**: Gera um novo arquivo CSV com todos os dados corrigidos e um arquivo JSON simplificado apenas com nomes e telefones.
* **Filtro de Relevância**: O relatório JSON ignora automaticamente registros que não possuem nenhum telefone preenchido.

## 🛠️ Tecnologias Utilizadas

* **Python 3**: Linguagem de programação.
* **CSV Module**: Biblioteca nativa para leitura e escrita de arquivos tabulares.
* **JSON Module**: Para estruturação e formatação de dados em objetos.
* **RE (Regex)**: Expressões regulares para filtragem dinâmica de cabeçalhos.
* **Typing**: Uso de Type Hinting para garantir a integridade e clareza do código.

## 🏗️ Estrutura do Projeto

O script foi modularizado em funções específicas para garantir a organização e facilidade de manutenção:

* `main.py`: Coordena o fluxo principal, desde a leitura do `contacts.csv` até o salvamento dos novos arquivos.
* `replace_prefix()`: Lógica isolada para a substituição dos tokens numéricos.
* `process_phone_field()`: Gerencia a divisão e reagrupamento de campos que contêm múltiplos números.
* `export_json()`: Transforma a lista de dicionários do CSV em um formato JSON estruturado e limpo.

## Como Executar

1.  **Pré-requisitos**: Certifique-se de que o arquivo original está nomeado como `contacts.csv` na raiz do projeto.
2.  **Execução**:
    ```bash
    python main.py
    ```
3.  **Saída**:
    * `contacts_modified.csv`: Arquivo completo com os prefixos atualizados.
    * `contacts_view.json`: Visão simplificada para conferência rápida de contatos.

## 🧠 Conceitos Aplicados

* **List Comprehension**: Utilizada para filtragem de colunas e processamento de listas de telefones de forma concisa.
* **DictReader & DictWriter**: Manipulação do CSV como dicionários, facilitando o acesso aos dados através dos nomes das colunas.
* **String Manipulation**: Uso intensivo de métodos como `startswith()`, `split()` e `join()`.
* **Data Cleaning**: Técnicas de normalização de dados para garantir que campos vazios ou nulos não quebrem a aplicação.

---
*Projeto desenvolvido como parte do estudo de Python e Automação de Processos.*
