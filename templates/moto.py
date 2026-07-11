from flask import Flask, render_template

app = Flask(__name__)

@app.route("/o")
def o():
    return render_template("home.html")

app.run(host="0.0.0.0", port=6001, debug=True)
