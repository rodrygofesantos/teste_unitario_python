# conftest.py
# Arquivo de configuração do pytest.
# Garante que o diretório src esteja no caminho de importação.

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
