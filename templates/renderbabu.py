from flask import Flask, render_template

app = Flask(__name__)
@app.route("/hmo")
def hmo():
    return render_template("home.html")

app.run(host="0.0.0.0", port=8100, debug=True)
