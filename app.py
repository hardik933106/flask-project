from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello Sir/Madam, This is my Flask Practical Project"

@app.route('/about')
def about():
    return "This project is created using Flask"

if __name__ == '__main__':
    app.run(debug=True)