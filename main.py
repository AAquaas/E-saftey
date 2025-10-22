from flask import Flask, render_template, send_from_directory, url_for, redirect, request

app = Flask(__name__, static_folder='static')

@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html', subtitle="Home")

@app.route('/quiz')
def quiz():
    return render_template('quiz.html', subtitle="Quiz")

@app.route('/tips')
def tips():
    return render_template('tips.html', subtitle="Tips")

if __name__ == '__main__':
    app.run(debug=True)
