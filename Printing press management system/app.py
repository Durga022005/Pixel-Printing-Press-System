from flask import Flask, render_template, request, redirect, session, flash
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "supersecretkey"

# ===============================
# DATABASE CONNECTION
# ===============================
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="durga@system2025",
    database="printingpress"
)
# ===============================
# HOME PAGE
# ===============================
@app.route('/')
def home():
    cursor = db.cursor(dictionary=True)

    # Optional: show first 4 designs as featured
    cursor.execute("SELECT * FROM designs LIMIT 4")
    featured_designs = cursor.fetchall()

    return render_template("home.html", featured_designs=featured_designs)


# ===============================
# USER REGISTER
# ===============================
@app.route('/user/register', methods=['GET','POST'])
def user_register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        password = generate_password_hash(request.form['password'])

        cursor = db.cursor()

        cursor.execute("""
        INSERT INTO users (name,email,phone,password)
        VALUES (%s,%s,%s,%s)
        """,(name,email,phone,password))

        db.commit()

        flash("Registration Successful")

        return redirect('/user/login')

    return render_template('user/user_register.html')


# ===============================
# USER LOGIN
# ===============================
@app.route('/user/login', methods=['GET','POST'])
def user_login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        cursor = db.cursor(dictionary=True)

        cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (email,)
        )

        user = cursor.fetchone()

        if user and check_password_hash(user['password'], password):

            session['user_id'] = user['user_id']
            session['role'] = 'user'

            return redirect('/user/dashboard')

        else:
            flash("Invalid Credentials")

    return render_template('user/user_login.html')


# ===============================
# USER DASHBOARD
# ===============================
@app.route('/user/dashboard')
def user_dashboard():

    if 'user_id' not in session:
        return redirect('/user/login')

    user_id = session['user_id']

    cursor = db.cursor(dictionary=True)

    cursor.execute(
    "SELECT * FROM orders WHERE user_id=%s",
    (user_id,)
    )

    orders = cursor.fetchall()

    total = len(orders)

    pending = len(
    [o for o in orders if o['order_status']=="Pending"]
    )

    completed = len(
    [o for o in orders if o['order_status']=="Completed"]
    )

    return render_template(
        "user/user_dashboard.html",
        total=total,
        pending=pending,
        completed=completed
    )


# ===============================
# PLACE ORDER
# ===============================
@app.route('/user/place_order', methods=['GET','POST'])
def place_order():

    if 'user_id' not in session:
        return redirect('/user/login')

    cursor = db.cursor(dictionary=True)

    # load designs
    cursor.execute("SELECT * FROM designs")
    services = cursor.fetchall()

    if request.method == 'POST':

        design_id = request.form.get('design_id')
        quantity = int(request.form.get('quantity'))

        cursor.execute(
        "SELECT price FROM designs WHERE id=%s",
        (design_id,)
        )

        design = cursor.fetchone()

        price = design['price']
        total = price * quantity

        cursor.execute("""
        INSERT INTO orders
        (user_id, design_id, quantity, price_per_unit, total_amount, order_status)
        VALUES (%s,%s,%s,%s,%s,%s)
        """,(session['user_id'], design_id, quantity, price, total, "Pending"))

        db.commit()

        flash("Order Placed Successfully")

        return redirect('/user/orders')

    return render_template('user/place_order.html', services=services)
# ===============================
# USER VIEW ORDERS
# ===============================
@app.route('/user/orders')
def user_orders():

    if 'user_id' not in session:
        return redirect('/user/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
SELECT o.*, d.title AS service_name
FROM orders o
LEFT JOIN designs d
ON o.design_id = d.id
WHERE o.user_id=%s
""",(session['user_id'],))
    orders = cursor.fetchall()

    return render_template('user/user_orders.html', orders=orders)


# ===============================
# USER PROFILE
# ===============================
@app.route("/user/profile")
def user_profile():

    if 'user_id' not in session:
        return redirect('/user/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute(
    "SELECT * FROM users WHERE user_id=%s",
    (session['user_id'],)
    )

    user = cursor.fetchone()

    return render_template("user/profile.html", user=user)


# ===============================
# DESIGN GALLERY
# ===============================
@app.route('/user/designs')
def user_designs():

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM designs")

    designs = cursor.fetchall()

    return render_template(
        "user/user_designs.html",
        designs=designs
    )


# ===============================
# BOOK DESIGN
# ===============================

@app.route("/user/book/<int:id>", methods=["POST"])
def book_design(id):

    if 'user_id' not in session:
        return redirect('/user/login')

    quantity = request.form.get('quantity')
    
    if not quantity or quantity.strip() == "":
        return "Please enter quantity"
    
    try:
        quantity = int(quantity)
    except ValueError:
        return "Invalid quantity"
    
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM designs WHERE id=%s",(id,))
    design = cursor.fetchone()

    price = design['price']
    total = price * quantity

    cursor.execute("""
    INSERT INTO orders
    (user_id, design_id, quantity, price_per_unit, total_amount, order_status)
    VALUES (%s,%s,%s,%s,%s,%s)
    """,(session['user_id'],id,quantity,price,total,"Pending"))

    db.commit()

    return redirect("/user/orders")

#------------category-------------#

@app.route("/user/category/<category>")
def category_designs(category):

    if 'user_id' not in session:
        return redirect('/user/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute(
    "SELECT * FROM designs WHERE category=%s",
    (category,)
    )

    designs = cursor.fetchall()

    return render_template(
        "user/category_designs.html",
        designs=designs,
        category=category
    )
# ===============================
# ADMIN LOGIN
# ===============================
@app.route('/admin', methods=['GET','POST'])
def admin_login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        cursor = db.cursor(dictionary=True)

        cursor.execute(
        "SELECT * FROM admin WHERE email=%s",
        (email,)
        )

        admin = cursor.fetchone()

        if admin and admin['password'] == password:

            session['admin_id'] = admin['admin_id']
            session['role'] = 'admin'

            return redirect('/admin/orders')

        else:
            flash("Invalid Admin Credentials")

    return render_template('admin/admin_login.html')


# ===============================
# ADMIN DASHBOARD
# ===============================
@app.route('/admin/dashboard')
def admin_dashboard():

    if session.get('role') != 'admin':
        return redirect('/admin')

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total_orders FROM orders")
    total_orders = cursor.fetchone()['total_orders']

    cursor.execute("""
    SELECT SUM(total_amount) AS revenue
    FROM orders
    WHERE order_status IN ('Completed','Delivered')
    """)

    revenue = cursor.fetchone()['revenue']

    return render_template(
        'admin/admin_dashboard.html',
        total_orders=total_orders,
        revenue=revenue
    )
# ===============================
# ADMIN VIEW ORDERS
# ===============================
@app.route('/admin/orders')
def admin_orders():

    if 'admin_id' not in session:
        return redirect('/admin')

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
SELECT o.*, u.name, d.title AS service_name
FROM orders o
JOIN users u ON o.user_id = u.user_id
LEFT JOIN designs d ON o.design_id = d.id
""")

    orders = cursor.fetchall()

    return render_template(
        'admin/admin_orders.html',
        orders=orders
    )
#----------------ADMIN UPLOAD ---------------#
@app.route("/admin/upload", methods=["GET","POST"])
def admin_upload():

    if request.method == "POST":

        image = request.files["image"]
        image.save("static/images/" + image.filename)

        flash("Poster uploaded successfully")

    return render_template("admin_upload.html")

#--------------ADMIN DELETE---------#
@app.route('/admin/delete_order/<int:order_id>', methods=['POST'])
def delete_order(order_id):

    if 'admin_id' not in session:
        return redirect('/admin')

    cursor = db.cursor()

    cursor.execute("DELETE FROM orders WHERE order_id=%s",(order_id,))

    db.commit()

    flash("Order Deleted Successfully")

    return redirect('/admin/orders')
# ===============================
# UPDATE ORDER STATUS
# ===============================
@app.route('/admin/update_status/<int:order_id>', methods=['POST'])
def update_status(order_id):

    if 'admin_id' not in session:
        return redirect('/admin')

    status = request.form['status']

# ✅ Status Flow Restriction
    allowed_status = ["Pending","Printing","Completed","Delivered"]

    if status not in allowed_status:
        return "Invalid Status"


    cursor = db.cursor()

    cursor.execute("""
    UPDATE orders
    SET order_status=%s
    WHERE order_id=%s
    """,(status, order_id))

    db.commit()

    return redirect('/admin/orders')

# ===============================
# TRACK ORDER STATUS
# ===============================

@app.route('/track_order/<int:order_id>')
def track_order(order_id):

    if 'user_id' not in session:
        return redirect('/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
    SELECT order_id, order_status
    FROM orders
    WHERE order_id=%s
    """,(order_id,))

    order = cursor.fetchone()

    return render_template("track_order.html", order=order)

# ===============================
# LOGOUT
# ===============================
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


# ===============================
if __name__ == "__main__":
    app.run(debug=True)