from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/students")
def students():
    return jsonify([
        {"name": "Arun", "score": 80},
        {"name": "Rahul", "score": 90},
        {"name": "Kiran", "score": 70}
    ])

if __name__ == "__main__":
    app.run()
