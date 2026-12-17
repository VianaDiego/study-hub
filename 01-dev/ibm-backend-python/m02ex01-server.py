from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    def jsonfy(arg):
        hello = {"new message": arg}
        return hello
    return jsonfy("Hello, World!")
