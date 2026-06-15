import pymysql

conexao = pymysql.connect(
    host="localhost",
    user="administrador",
    password="admin123",
    database="escola_equipamentos"
)

cursor = conexao.cursor()

cursor.execute("SELECT * FROM equipamentos")

dados = cursor.fetchall()

print("\nLISTA DE EQUIPAMENTOS\n")

for equipamento in dados:
    print(equipamento)

cursor.close()
conexao.close()