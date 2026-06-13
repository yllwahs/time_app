from flask import Flask, jsonify, request
import time
from collections import defaultdict
from functools import wraps

app = Flask(__name__)

# Счётчик запросов к /time
time_request_count = 0

def count_time_requests(f):
    """Декоратор для подсчёта запросов к /time"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        global time_request_count
        time_request_count += 1
        return f(*args, **kwargs)
    return decorated_function

@app.route('/time', methods=['GET'])
@count_time_requests
def get_time():
    """Возвращает текущее время в UNIX timestamp"""
    return jsonify({"time": int(time.time())})

@app.route('/metrics', methods=['GET'])
def get_metrics():
    """Возвращает количество запросов к /time"""
    return jsonify({"count": time_request_count})

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=6543)
