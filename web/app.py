"""
囚徒困境模拟系统 Web应用

Flask应用主文件，提供Web界面和API接口。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from flask_socketio import SocketIO, emit

app = Flask(__name__,
            template_folder='templates',
            static_folder='static')
app.config['SECRET_KEY'] = 'prisoner-dilemma-simulation'
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

from web.api import game_api, tournament_api, evolution_api, spatial_api, society_api

app.register_blueprint(game_api.bp, url_prefix='/api/game')
app.register_blueprint(tournament_api.bp, url_prefix='/api/tournament')
app.register_blueprint(evolution_api.bp, url_prefix='/api/evolution')
app.register_blueprint(spatial_api.bp, url_prefix='/api/spatial')
app.register_blueprint(society_api.bp, url_prefix='/api/society')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/game')
def game():
    return render_template('game.html')


@app.route('/tournament')
def tournament():
    return render_template('tournament.html')


@app.route('/evolution')
def evolution():
    return render_template('evolution.html')


@app.route('/spatial')
def spatial():
    return render_template('spatial.html')


@app.route('/society')
def society():
    return render_template('society.html')


@app.route('/api/strategies')
def get_strategies():
    from strategies import (
        AlwaysCooperate, AlwaysDefect, Random,
        TitForTat, GenerousTitForTat, SuspiciousTitForTat, TitForTwoTats,
        Grudger, Joss
    )
    strategies = [
        {'name': 'Always Cooperate', 'class': 'AlwaysCooperate', 'description': '始终合作'},
        {'name': 'Always Defect', 'class': 'AlwaysDefect', 'description': '始终背叛'},
        {'name': 'Random', 'class': 'Random', 'description': '随机策略'},
        {'name': 'Tit For Tat', 'class': 'TitForTat', 'description': '以牙还牙'},
        {'name': 'Generous Tit For Tat', 'class': 'GenerousTitForTat', 'description': '宽容的以牙还牙'},
        {'name': 'Suspicious Tit For Tat', 'class': 'SuspiciousTitForTat', 'description': '怀疑的以牙还牙'},
        {'name': 'Tit For Two Tats', 'class': 'TitForTwoTats', 'description': '两报还一报'},
        {'name': 'Grudger', 'class': 'Grudger', 'description': '记仇者'},
        {'name': 'Joss', 'class': 'Joss', 'description': 'Joss策略'},
    ]
    return jsonify(strategies)


@app.route('/api/payoff')
def get_payoff():
    from core.payoff import PayoffMatrix
    matrix = PayoffMatrix()
    return jsonify({
        'T': matrix.T,
        'R': matrix.R,
        'P': matrix.P,
        'S': matrix.S,
        'matrix': {
            'CC': matrix.get_payoff('C', 'C'),
            'CD': matrix.get_payoff('C', 'D'),
            'DC': matrix.get_payoff('D', 'C'),
            'DD': matrix.get_payoff('D', 'D')
        }
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') != 'production'
    socketio.run(app, debug=debug, host='0.0.0.0', port=port)
