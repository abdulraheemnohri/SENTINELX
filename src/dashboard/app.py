from flask import Flask, render_template, jsonify, request
import sys
import os

# Add parent directory to path to import src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from src.main import SentinelX

app = Flask(__name__)
sentinel = SentinelX()
sentinel.train_baseline()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/stats')
def get_stats():
    # Return some mock/real stats from sentinel
    return jsonify({
        "mode": sentinel.decision_engine.mode,
        "threats_blocked": len(sentinel.rule_engine.rules),
        "active_alerts": len(sentinel.memory.short_term_memory),
        "status": "Healthy"
    })

@app.route('/api/simulate', methods=['POST'])
def simulate():
    attack_type = request.json.get('attack_type', 'Normal')
    sentinel.run_cycle(attack_type)
    last_event = sentinel.memory.short_term_memory[-1] if sentinel.memory.short_term_memory else {}
    return jsonify(last_event)

@app.route('/api/logs')
def get_logs():
    return jsonify(sentinel.memory.short_term_memory[-10:])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
