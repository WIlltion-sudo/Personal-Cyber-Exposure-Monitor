from flask import Flask

app = Flask(__name__)

@app.route("/")

def home():

    return """
    <h1>Personal Cyber Exposure Monitor</h1>
    <h2>Exposure Score: 72</h2>
    """

app.run(debug=True)
