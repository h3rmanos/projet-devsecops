import os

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


def mention(note):
    if note >= 18:
        return "excellent"
    if note >= 16:
        return "tres bien"
    if note >= 14:
        return "bien"
    if note >= 12:
        return "assez bien"
    if note >= 10:
        return "reussi"
    return "echec"
