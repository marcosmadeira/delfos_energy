# scripts/init_target_db.py
from target_db.init_db import init_db

print("Criando tabelas do target_db...")
init_db()
print("Tabelas criadas com sucesso!")