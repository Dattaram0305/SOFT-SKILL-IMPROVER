from flask import Flask, render_template, redirect, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/home')
def home_page():
    # Login se aane ke baad yahi khulega
    name = request.args.get('email', 'Student')
    return render_template("dashboard.html", name=name)

@app.route('/skill/<name>')
def skill(name):
    return render_template("skill.html", skill=name)
@app.route('/communication')
def communication():
    return render_template("skill.html", skill="Communication")

@app.route('/practice', methods=['GET', 'POST'])
def practice():
    message = ""
    answer = ""
    if request.method == 'POST':
        answer = request.form.get('answer', '')
        if answer:
            message = "Great! Tumne jawab diya: " + answer
        else:
            message = "Please kuch likho pehle!"

    return render_template("practice.html", message=message, answer=answer)
@app.route('/quiz')
def quiz():
    return render_template("quiz.html")

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Register dabane ke baad Login page pe bhej do
        return redirect('/login')
    return render_template("register.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Login dabane ke baad Dashboard / Home pe bhej do
        email = request.form.get('email', 'Student')
        return redirect('/home?email=' + email)
    return render_template("login.html")

@app.route('/logout')
def logout():
    return redirect('/login')
@app.route('/api/quiz')
def api_quiz():
    questions = [
        {"id": 1, "q": "Introduce yourself in English"},
        {"id": 2, "q": "What is your favourite skill?"},
        {"id": 3, "q": "How do you say 'Namaste' in English?"},
        {"id": 4, "q": "Speak about your daily routine"},
        {"id": 5, "q": "What do you want to become?"}
    ]
    return jsonify(questions)
@app.route('/progress')
def progress():
        return "<h1>Communication Skills</h1><p>Speak clearly, listen carefully.</p><a href='/'>Back to Home</a>"



@app.route('/time')
def time_page():
    return "<h1>Time Management</h1><p>Manage your time well, do work on time.</p><a href='/'>Back to Home</a>"

@app.route('/confidence')
def confidence_page():
    return "<h1>Confidence</h1><p>Believe in yourself and speak confidently.</p><a href='/'>Back to Home</a>"

@app.route('/<name>')
def any_page(name):
    return f"<h1>{name.title()}</h1><p>This is {name} skill page.</p><a href='/'>Back to Home</a>"
if __name__ == '__main__':
    app.run(debug=True)




