import os
import sys
from unittest.mock import patch
import Registros

# Clean up before testing
if os.path.exists("registros.txt"):
    os.remove("registros.txt")
if os.path.exists("categorias.txt"):
    os.remove("categorias.txt")

def test_flow():
    print("Testing initialization...")
    Registros.ensure_files_exist()
    assert os.path.exists("categorias.txt")
    assert os.path.exists("registros.txt")
    print("Initialization OK.")

    print("Testing add_category...")
    # Mock inputs: Category Name, Enter to continue
    with patch('builtins.input', side_effect=["TesteCat", ""]):
        Registros.add_category()
    
    with open("categorias.txt", "r", encoding="utf-8") as f:
        content = f.read()
        assert "TesteCat" in content
    print("add_category OK.")

    print("Testing add_expense...")
    # Inputs: Date, Amount, Category Index (1-based, so 6 for TesteCat if 5 defaults exist), Description, Enter
    # Default cats: Alimentação, Transporte, Lazer, Contas, Outros (5 total)
    # So TesteCat should be 6th.
    with patch('builtins.input', side_effect=["2025-01-01", "100.50", "6", "Descricao Teste", ""]):
        Registros.add_expense()
    
    with open("registros.txt", "r", encoding="utf-8") as f:
        content = f.read()
        # Expected: 2025-01-01|TesteCat|100.50|Descricao Teste
        assert "2025-01-01|TesteCat|100.50|Descricao Teste" in content
    print("add_expense OK.")

    print("Testing list_expenses...")
    # We can't easily assert print output without capturing stdout, but we can call it to ensure no crash
    with patch('builtins.input', side_effect=[""]):
        Registros.list_expenses()
    print("list_expenses run OK.")

    print("All tests passed!")

if __name__ == "__main__":
    test_flow()
