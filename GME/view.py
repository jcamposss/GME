import sqlite3 as lite
con = lite.connect('dados.db')
def inserir_form(i): #inserir dados
    with con:
        cur = con.cursor() 
        query = "INSERT INTO inventario (equipamento, setor, marca, serie, descricao, ordem_de_servico, data_de_chegada, data_de_saida, valor_de_peca, valor_de_servico, tecnico) VALUES(?,?,?,?,?,?,?,?,?,?,?)"
        cur.execute(query,i)

def atualizar_form(i): #atualizar dados
    with con:
        cur = con.cursor() 
        query = "UPDATE inventario SET equipamento=?, setor=?, marca=?, serie=?, ordem_de_servico=?, data_de_chegada=?, data_de_saida=?, valor_de_peca=?, valor_de_servico=? WHERE id=?"
        cur.execute(query,i)

def deletar_form(i): #Deletar dados
    with con: 
        cur= con.cursor()
        query ="DELETE FROM inventario WHERE id=?"
        cur.execute(query,i)

def ver_form(id): #Faz a separação de itens específico
    ver_dados=[]
    with con:
        cur = con.cursor()
        query = "SELECT * FROM inventario WHERE id=?"
        cur.execute(query,id) 

        rows = cur.fetchall()
        for row in rows:
          ver_dados.append(row)


