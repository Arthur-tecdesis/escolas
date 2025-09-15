import sqlite3

# Conectar ao banco de dados
conn = sqlite3.connect('escola.db')
cursor = conn.cursor()

# Criar tabela
cursor.execute('''
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER,
    curso TEXT
)
''')

# Inserir dados
cursor.execute("INSERT INTO alunos (nome, idade, curso) VALUES ('Arthur', 18, 'Psicologia')")
cursor.execute("INSERT INTO alunos (nome, idade, curso) VALUES ('Fulana', 22, '')")

# Salvar as mudanças
conn.commit()

# Consultar dados
cursor.execute("SELECT * FROM alunos")
resultados = cursor.fetchall()

print("Dados dos alunos:")
for linha in resultados:
    print(linha)

# Fechar conexão
conn.close()