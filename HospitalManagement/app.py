# from flask import Flask, render_template, send_from_directory
# import os

# app = Flask(__name__)

# # Serve images from 'images/' folder
# @app.route('/images/<filename>')
# def get_image(filename):
#     return send_from_directory(os.path.join(app.root_path, 'images'), filename)

# @app.route('/')
# def home():
#     return render_template('home.html')

# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
import mysql.connector
import os

app = Flask(__name__)
app.secret_key = 'secret123'

# MySQL configuration
db = mysql.connector.connect(
    host="localhost",
    user="root",               # Replace with your MySQL username
    password="kol@mind1",       # Replace with your MySQL password
    database="hospital_db"
)
cursor = db.cursor(dictionary=True)

# -----------------------------
# Serve images from 'images/' folder
# -----------------------------
@app.route('/images/<path:filename>')
def get_image(filename):
    return send_from_directory(os.path.join(app.root_path, 'images'), filename)

# -----------------------------
# Home Page
# -----------------------------
@app.route('/')
def home():
    return render_template('home.html')

# -----------------------------
# Receptionist Module
# -----------------------------
@app.route('/receptionist')
def receptionist_home():
    return render_template('receptionist_home.html')

@app.route('/receptionist/admit', methods=['GET', 'POST'])
def admit_patient():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        address = request.form['address']
        phone = request.form['phone']
        disease_category = request.form['disease_category']

        sql = """INSERT INTO patients 
                 (name, age, gender, address, phone, disease_category, admitted)
                 VALUES (%s, %s, %s, %s, %s, %s, %s)"""
        cursor.execute(sql, (name, age, gender, address, phone, disease_category, True))
        db.commit()
        flash('Patient admitted successfully!', 'success')
        return redirect(url_for('receptionist_home'))

    return render_template('admit_patient.html')

@app.route('/receptionist/patients')
def view_patients():
    cursor.execute("SELECT * FROM patients WHERE admitted=TRUE")
    patients = cursor.fetchall()
    return render_template('patients_list.html', patients=patients)

@app.route('/receptionist/discharge/<int:patient_id>')
def discharge_patient(patient_id):
    print("patient_id", patient_id)
    cursor.execute("SELECT bill_cleared FROM patients WHERE patient_id=%s", (patient_id,))
    patient = cursor.fetchone()
    if not patient:
        flash('Patient not found!', 'error')
        return redirect(url_for('view_patients'))

    if patient['bill_cleared']:
        cursor.execute("UPDATE patients SET discharged=TRUE, admitted=FALSE WHERE patient_id=%s", (patient_id,))
        db.commit()
        flash('Patient discharged successfully!', 'success')
    else:
        flash('Cannot discharge. Bill not cleared!', 'error')

    return redirect(url_for('view_patients'))

if __name__ == '__main__':
    app.run(debug=True)

