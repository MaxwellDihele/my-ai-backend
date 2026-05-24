from flask import Flask
from api.chat import chat_bp
from api.ingest import ingest_bp
from api.admin import admin_bp

app = Flask(__name__)

app.register_blueprint(chat_bp, url_prefix="/chat")
app.register_blueprint(ingest_bp, url_prefix="/ingest")
app.register_blueprint(admin_bp, url_prefix="/admin")

@app.route("/")
def home():
    return {"status": "AI SaaS running"}

if __name__ == "__main__":
    app.run()
