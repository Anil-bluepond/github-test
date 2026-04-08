from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Hello from Flask --------deploy from.....DEV...v5....."})

# Only needed for local debugging; Azure will use a startup command
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000)
