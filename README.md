# Controle de Gastos (Termux Version)

Aplicação simples em Python para controle de gastos, otimizada para execução no Termux (Android) ou qualquer terminal.

## Funcionalidades

*   **Registrar Gasto**: Salva data, categoria, valor e descrição.
*   **Adicionar Categoria**: Permite criar novas categorias personalizadas.
*   **Listar Categorias**: Exibe todas as categorias cadastradas.
*   **Listar Todos os Gastos**: Visualização tabular de todos os registros diretamente no terminal.
*   **Exportar Gastos**: Gera um arquivo `.txt` (separado por TAB) compatível com Excel/Google Sheets.
*   **Armazenamento em Texto**: Todos os dados são salvos em arquivos `.txt` simples (`registros.txt` e `categorias.txt`), facilitando o backup e a leitura manual se necessário.

## Como Usar

1.  Certifique-se de ter o Python instalado (`pkg install python` no Termux).
2.  Execute o script:
    ```bash
    python Registros.py
    ```
3.  Siga as opções do menu interativo.

## Estrutura de Arquivos

*   `Registros.py`: Código fonte principal.
*   `registros.txt`: Banco de dados de despesas (Data|Categoria|Valor|Descrição).
*   `categorias.txt`: Banco de dados de categorias.
