import os
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Palm Payment Backend is Live!"

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
