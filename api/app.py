from flask import Flask 
from flask import jsonify, request, render_template
from flask_mysqldb import MySQL

app= Flask(__name__)
app.secret_key= 'compa'
mysql=MySQL()
app.config["MYSQL_HOST"]= 'localhost'
app.config["MYSQL_PORT"]= 3306
app.config["MYSQL_USER"]= 'root'
app.config["MYSQL_PASSWORD"]= ''
app.config["MYSQL_DB"]= 'erazo'
mysql.init_app(app)

# primer script de la api
@app.route('/data', methods=['GET'])
def get_data():
    conexion= mysql.connection
    cursor= conexion.cursor()
    cursor.execute("SELECT * FROM sellos")
    data= cursor.fetchall()
    conexion.commit()
    return jsonify(data)

# segundo scripr de la api
@app.route('/data/<int:id>', methods=['GET'])
def get_data_by_id(id):
    conexion= mysql.connection
    cursor= conexion.cursor()
    cursor.execute("SELECT * FROM sellos WHERE id=%s",[id])
    data= cursor.fetchall()
    conexion.commit()
    return jsonify(data)
# tercer script de la api
@app.route('/data',methods=['POST'])
def add_data():
    if request.method == 'POST':
        incauca= request.json['incauca']
        email= request.json['email']
        conexion= mysql.connection
        cursor= conexion.cursor()
        cursor.execute("INSERT INTO sellos (incauca,email) VALUES (%s,%s)",(incauca,email))
        conexion.commit()
        return jsonify(["agregado"])

# cuarto script de la api 
@app.route('/data/<int:id>', methods=['PUT'])
def update_data(id):
    incauca= request.json['incauca']
    email= request.json['email']
    conexion= mysql.connection
    cursor= conexion.cursor()
    cursor.execute("UPDATE sellos SET incauca=%s, email=%s WHERE id=%s", (incauca,email,id))
    conexion.commit()
    return jsonify(['actualizado'])

# script para borrar datos de la db
@app.route('/data/<int:id>', methods=['DELETE'])
def data_delete(id):
    conexion= mysql.connection
    cursor= conexion.cursor()
    cursor.execute("DELETE FROM sellos WHERE id=%s",[id])
    conexion.commit()
    return jsonify(['borrado'])



if __name__ == '__main__': app.run(debug=True)