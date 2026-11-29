from flask import Flask, render_template, jsonify
from database import DatabaseManager
from models import Cafe, Products

# Configuration app 
app = Flask(__name__)
db = DatabaseManager()


# CLIENT SIDE
@app.route('/')
def hello():
  return render_template("index.html")


@app.route('/api/info', methods=['GET'])
def post_info():
  return jsonify(db.get_cafe_info()), 201


@app.route('/api/products', methods=['GET'])
def post_products():
  return jsonify(db.get_products()), 201


#ADMIN SIDE
@app.route('/admin', methods=['GET'])
def admin():
  return render_template('admin.html')


if __name__ == '__main__':
  app.run(debug=True)