# import mysql.connector

# conn = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="2791",
#     database="biblioteca"
# )

# print('Conexión exitosa 🐷🐷🐷')

# cursor = conn.cursor()

# cursor.execute('SELECT VERSION()')

# resultado = cursor.fetchone()

# print(resultado)

# cursor.close()
# conn.close()


from prompt_toolkit import prompt


def input_con_default(mensaje, texto_default):
    return prompt(mensaje, default=texto_default)


nombre = input_con_default("Nombre: ", "Jean")

print("Tu nombre es:", nombre)
