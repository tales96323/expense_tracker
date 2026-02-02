import datetime
import csv
import sys
import os

EXPENSES_FILE = "registros.txt"
CATEGORIES_FILE = "categorias.txt"

def ensure_files_exist():
    # Ensure categories file exists
    if not os.path.exists(CATEGORIES_FILE):
        with open(CATEGORIES_FILE, 'w', encoding='utf-8') as f:
            default_categories = ['Alimentação', 'Transporte', 'Lazer', 'Contas', 'Outros']
            for cat in default_categories:
                f.write(f"{cat}\n")
        print("Arquivo de categorias criado com padrões.")
    
    # Ensure expenses file exists
    if not os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, 'w', encoding='utf-8') as f:
            # Header line for clarity, though we process data lines
            # Format: Date|Category|Amount|Description
            pass 

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_categories():
    categories = []
    if os.path.exists(CATEGORIES_FILE):
        with open(CATEGORIES_FILE, 'r', encoding='utf-8') as f:
            categories = [line.strip() for line in f if line.strip()]
    return categories

def add_category():
    clear_screen()
    print("--- Adicionar Nova Categoria ---")
    name = input("Nome da categoria: ").strip()
    if not name:
        return
    
    categories = get_categories()
    if name in categories:
        print("Erro: Essa categoria já existe.")
    else:
        with open(CATEGORIES_FILE, 'a', encoding='utf-8') as f:
            f.write(f"{name}\n")
        print(f"Categoria '{name}' adicionada com sucesso!")
    
    input("\nPressione Enter para continuar...")

def list_categories(return_list=False):
    categories = get_categories()
    
    if return_list:
        return categories

    print("\n--- Categorias ---")
    for idx, cat in enumerate(categories, 1):
        print(f"{idx}. {cat}")
    return categories

def add_expense():
    clear_screen()
    print("--- Registrar Gasto ---")
    
    # Date input
    date_str = input("Data (AAAA-MM-DD) [Hoje]: ").strip()
    if not date_str:
        date_str = datetime.date.today().isoformat()
    else:
        try:
            datetime.datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            print("Formato de data inválido. Use AAAA-MM-DD.")
            input("\nPressione Enter para voltar...")
            return

    # Amount input
    try:
        amount_str = input("Valor: ").replace(',', '.')
        amount = float(amount_str)
    except ValueError:
        print("Valor inválido.")
        input("\nPressione Enter para voltar...")
        return

    # Category selection
    categories = list_categories(return_list=True)
    if not categories:
        print("Nenhuma categoria encontrada. Crie uma primeiro.")
        input("\nPressione Enter para voltar...")
        return

    print("\nCategorias disponíveis:")
    for idx, cat in enumerate(categories, 1):
        print(f"{idx}. {cat}")
    
    try:
        cat_idx = int(input("\nNúmero da Categoria: ")) - 1
        if 0 <= cat_idx < len(categories):
            category = categories[cat_idx]
        else:
            print("Categoria inválida.")
            input("\nPressione Enter para voltar...")
            return
    except ValueError:
        print("Número inválido.")
        input("\nPressione Enter para voltar...")
        return

    description = input("Descrição (Opcional): ").strip()

    # Save to file
    # Format: Date|Category|Amount|Description
    with open(EXPENSES_FILE, 'a', encoding='utf-8') as f:
        f.write(f"{date_str}|{category}|{amount:.2f}|{description}\n")
    
    print("\nGasto registrado com sucesso!")
    input("\nPressione Enter para continuar...")

def list_expenses():
    clear_screen()
    print("--- Listagem de Gastos ---")
    
    if not os.path.exists(EXPENSES_FILE) or os.path.getsize(EXPENSES_FILE) == 0:
        print("Nenhum registro encontrado.")
        input("\nPressione Enter para continuar...")
        return

    print(f"{'Data':<12} | {'Categoria':<15} | {'Valor':<10} | {'Descrição'}")
    print("-" * 60)

    try:
        with open(EXPENSES_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip(): continue
                parts = line.strip().split('|')
                if len(parts) >= 3:
                    date, category, amount, *desc = parts
                    description = desc[0] if desc else ""
                    print(f"{date:<12} | {category:<15} | R$ {amount:<7} | {description}")
    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")

    input("\nPressione Enter para continuar...")

def export_expenses():
    clear_screen()
    print("--- Exportar Gastos (.txt) ---")
    
    start_date = input("Data Inicial (AAAA-MM-DD) [Opcional]: ").strip()
    end_date = input("Data Final (AAAA-MM-DD) [Opcional]: ").strip()
    
    filename = "gastos_exportados.txt"
    count = 0
    try:
        with open(EXPENSES_FILE, 'r', encoding='utf-8') as infile, \
             open(filename, 'w', newline='', encoding='utf-8') as outfile:
            
            writer = csv.writer(outfile, delimiter='\t')
            writer.writerow(['Data', 'Categoria', 'Valor', 'Descrição'])
            
            for line in infile:
                if not line.strip(): continue
                parts = line.strip().split('|')
                if len(parts) < 3: continue
                
                date, category, amount, *desc = parts
                description = desc[0] if desc else ""
                
                # Filter by date
                if start_date and date < start_date: continue
                if end_date and date > end_date: continue
                
                writer.writerow([date, category, amount.replace('.', ','), description])
                count += 1
        
        if count > 0:
            print(f"\nArquivo gerado com sucesso: {filename}")
            print(f"Foram exportados {count} registros.")
        else:
            print("\nNenhum registro encontrado no período selecionado.")
            
    except Exception as e:
        print(f"Erro ao exportar: {e}")
    
    input("\nPressione Enter para continuar...")

def main_menu():
    while True:
        clear_screen()
        print("=== CONTROLE DE GASTOS (TXT) ===")
        print("1. Registrar Gasto")
        print("2. Adicionar Categoria")
        print("3. Listar Categorias")
        print("4. Listar Todos os Gastos")
        print("5. Exportar Gastos")
        print("6. Sair")
        
        choice = input("\nEscolha uma opção: ").strip()
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            add_category()
        elif choice == '3':
            clear_screen()
            list_categories()
            input("\nPressione Enter para continuar...")
        elif choice == '4':
            list_expenses()
        elif choice == '5':
            export_expenses()
        elif choice == '6':
            print("Saindo...")
            sys.exit()
        else:
            input("Opção inválida. Pressione Enter...")

if __name__ == "__main__":
    ensure_files_exist()
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nSaindo...")

