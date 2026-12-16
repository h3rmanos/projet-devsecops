import os
import subprocess

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(message="Hello from Flask", version=os.getenv("APP_VERSION", "dev"))


@app.get("/healthz")
def healthz():
    return jsonify(status="ok"), 200


@app.get("/about")
def about():
    return jsonify(project="projet-devsecops", author="Daniel"), 200


def lister():
    return subprocess.run("ls", shell=True)
