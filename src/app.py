from flask import Flask, jsonify
import time

app = Flask(__name__)

@app.route('/time', methods=['GET'])
def get_time():
    return jsonify({"time": int(time.time())})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=6543)
