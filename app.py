from flask import Flask, render_template, request, redirect, url_for
import pymysql

app = Flask(__name__)

# ------------------ MySQL Connection ------------------
def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='vishnu@123',
        database='crud',
        cursorclass=pymysql.cursors.DictCursor
    )

# ------------------ Read Operation ------------------
@app.route('/')
def index():
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM students")
        students = cur.fetchall()
    conn.close()
    return render_template('index.html', students=students)

# ------------------ Create Operation ------------------
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("INSERT INTO students(name, email) VALUES(%s, %s)", (name, email))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

# ------------------ Update Operation ------------------
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    conn = get_connection()
    with conn.cursor() as cur:
        if request.method == 'POST':
            name = request.form['name']
            email = request.form['email']
            cur.execute("UPDATE students SET name=%s, email=%s WHERE id=%s", (name, email, id))
            conn.commit()
            conn.close()
            return redirect(url_for('index'))

        # Fetch student data to pre-fill the edit form
        cur.execute("SELECT * FROM students WHERE id=%s", (id,))
        student = cur.fetchone()
    conn.close()
    return render_template('edit.html', student=student)

# ------------------ Delete Operation ------------------
@app.route('/delete/<int:id>', methods=['GET'])
def delete_student(id):
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("DELETE FROM students WHERE id=%s", (id,))
        conn.commit()
    conn.close()
    return redirect(url_for('index'))

# ------------------ Run App ------------------
if __name__ == "__main__":
    app.run(debug=True)



