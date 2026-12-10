import os
from flask import Flask, render_template

app = Flask(__name__)

posts = [
    {"title": "Welcome to Cloud DevOps", "summary": "Automated CI/CD with GitHub Actions and Azure App Service."},
    {"title": "Flask on Linux", "summary": "Running Python web apps behind Gunicorn."}
]

@app.route("/")
def home():
    return render_template("index.html", posts=posts, env_name=os.getenv("APP_ENV", "Production"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)