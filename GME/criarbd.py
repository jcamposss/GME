import sqlite3 as lite # importando banco de dados sqllite

con = lite.connect ('dados.db') #criando conexão ao banco

with con:
    cur=con.cursor() 
    cur.execute("CREATE TABLE inventario(id INTEGER PRIMARY KEY AUTOINCREMENT, equipamento TEXT, setor TEXT, marca TEXT, serie TEXT, descricao TEXT, ordem_de_servico DECIMAL, data_de_chegada DATE, data_de_saida DATE, valor_de_peca DECIMAL, valor_de_servico DECIMAL, tecnico TEXT )")

