# app.py
from flask import Flask, request

app = Flask(__name__)

@app.route("/eval")
def eval_input():
    code = request.args.get("code")
    try:
        return str(eval(code))
    except Exception as e:
        return str(e)

app.run(debug=True)
