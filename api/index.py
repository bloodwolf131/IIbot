import json
from flask import Flask, request, jsonify
import sys
import os

# Добавляем корневую папку проекта в пути
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bot import handle_webhook

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    update = request.get_json()
    if update:
        handle_webhook(update)
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True)