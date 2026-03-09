from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "My First API is running!"

@app.route("/data")
def data():
    return jsonify({
        "name": "Alex",
        "age": 25,
        "city": "New York"
    })

if __name__ == "__main__":
    app.run(debug=True)