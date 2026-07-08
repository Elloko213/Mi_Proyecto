from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)
db = SQLAlchemy(app)

@app.route('/')
def home():
    return {"mensaje": "Backend funcionando"}

if __name__ == '__main__':
    app.run(debug=True, port=5000)