from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

DATABASE = "students.json"

def load_students():
    if os.path.exists(DATABASE):
        with open(DATABASE, "r") as file:
            return json.load(file)
    return []

def save_students(data):
    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)

@app.route('/')
def home():
    return render_template("1login.html")

@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']
    usertype = request.form['usertype']

    return render_template("index.html")

@app.route('/student')
def student():
    return render_template("bstudent.html")

@app.route('/teacher')
def teacher():
    return render_template("cteacher.html")

@app.route('/attendance')
def attendance():
    return render_template("dattendance.html")

@app.route('/examination')
def examination():
    return render_template("examination.html")

@app.route('/parent')
def parent():
    return render_template("fparent.html")

@app.route('/admission')
def admission():
    return render_template("admission.html")

@app.route('/admission/register', methods=['POST'])
def register():

    students = load_students()

    student = {
        "admissionNo": request.form['admissionNo'],
        "studentName": request.form['studentName'],
        "dob": request.form['dob'],
        "class": request.form['class'],
        "gender": request.form['gender'],
        "fatherName": request.form['fatherName'],
        "motherName": request.form['motherName'],
        "phone": request.form['phone'],
        "address": request.form['address']
    }

    students.append(student)
    save_students(students)

    return render_template(
        "success.html",
        admissionNo=student["admissionNo"],
        studentName=student["studentName"],
        dob=student["dob"],
        studentClass=student["class"],
        gender=student["gender"],
        fatherName=student["fatherName"],
        motherName=student["motherName"],
        phone=student["phone"],
        address=student["address"]
    )

@app.route('/students')
def students():
    data = load_students()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)