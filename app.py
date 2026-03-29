from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Flask על Render!</h1>"

@app.route("/hello/<name>")
def hello(name):
    return f"<h1>שלום {name}!</h1>"

if __name__ == "__main__":
    app.run()