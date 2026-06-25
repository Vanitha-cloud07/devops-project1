from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Cloud Engineer Project: AWS + Terraform + Jenkins + Kubernetes + Prometheus + Grafana"

@app.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)