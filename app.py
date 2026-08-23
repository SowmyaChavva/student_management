from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/students")
def students():
    student_list = [
        {"name": "Rahul", "course": "Computer Science", "year": 3},
        {"name": "Priya", "course": "Information Technology", "year": 2},
        {"name": "Arjun", "course": "Artificial Intelligence", "year": 4}
    ]

    return render_template("students.html", students=student_list)


@app.route("/about")
def about():
    return """
    <h1>Cloud-Based Student Management System</h1>
    <p>Developed using Python Flask.</p>
    <p>Deployment platform: Render Cloud</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)