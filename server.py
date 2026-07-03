from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/signal")
def signal():
    return jsonify({
        "pair": "EURUSD",
        "signal": "BUY"
    })

app.run()
