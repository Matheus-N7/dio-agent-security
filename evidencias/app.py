import sqlite3

# Cria o banco de teste com 1 usuário (só para o laboratório)
def criar_banco():
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS usuarios (username TEXT, password TEXT)")
    cursor.execute("DELETE FROM usuarios")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', '123456')")
    conexao.commit()
    conexao.close()

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()
    
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado"

# Execução do teste
criar_banco()
u = input("Usuário: ")
s = input("Senha: ")
print(fazer_login(u, s))