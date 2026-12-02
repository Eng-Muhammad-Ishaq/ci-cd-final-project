from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "SERVICERUNNING", 200


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    print("SERVICERUNNING", flush=True)
    app.run(host="0.0.0.0", port=8000)
