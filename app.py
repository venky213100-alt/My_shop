from flask import Flask, render_template, redirect, url_for, session
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = '_secret_key'

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'shoppingdb'

mysql = MySQL(app)

@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM products")
    data = cur.fetchall()
    cur.close()
    return render_template('index.html', products=data)

@app.route('/add/<int:id>')
def add_to_cart(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM products WHERE id=%s", (id,))
    product = cur.fetchone()
    cur.close()

    item = {'id': product[0], 'name': product[1], 'price': product[2]}

    if 'cart' not in session:
        session['cart'] = []
    session['cart'].append(item)
    session.modified = True
    return redirect(url_for('index'))

@app.route('/cart')
def cart():
    cart_items = session.get('cart', [])
    total = sum(item['price'] for item in cart_items)
    count = len(cart_items)
    return render_template('cart.html', cart=cart_items, total=total, count=count)

@app.route('/remove/<int:id>')
def remove(id):
    for item in session['cart']:
        if item['id'] == id:
            session['cart'].remove(item)
            break
    session.modified = True
    return redirect(url_for('cart'))

if __name__ == '__main__':
    app.run(debug=True)