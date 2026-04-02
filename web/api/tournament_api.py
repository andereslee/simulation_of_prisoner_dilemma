"""
锦标赛API模块
"""

from flask import Blueprint, jsonify, request
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from core.tournament import Tournament

bp = Blueprint('tournament', __name__)

_strategy_map = None

def get_strategy_map():
    global _strategy_map
    if _strategy_map is None:
        from strategies import (
            AlwaysCooperate, AlwaysDefect, Random,
            TitForTat, GenerousTitForTat, SuspiciousTitForTat, TitForTwoTats,
            Grudger, Joss
        )
        _strategy_map = {
            'AlwaysCooperate': AlwaysCooperate,
            'AlwaysDefect': AlwaysDefect,
            'Random': Random,
            'TitForTat': TitForTat,
            'GenerousTitForTat': GenerousTitForTat,
            'SuspiciousTitForTat': SuspiciousTitForTat,
            'TitForTwoTats': TitForTwoTats,
            'Grudger': Grudger,
            'Joss': Joss
        }
    return _strategy_map


@bp.route('/run', methods=['POST'])
def run_tournament():
    data = request.json
    strategy_names = data.get('strategies', [])
    rounds = data.get('rounds', 100)
    noise = data.get('noise', 0.0)
    repetitions = data.get('repetitions', 1)
    
    strategy_map = get_strategy_map()
    
    strategies = []
    for name in strategy_names:
        if name in strategy_map:
            strategies.append(strategy_map[name]())
    
    if len(strategies) < 2:
        return jsonify({'error': 'Need at least 2 strategies'}), 400
    
    tournament = Tournament(rounds=rounds, noise=noise)
    result = tournament.run(strategies, repetitions=repetitions)
    
    return jsonify({
        'rankings': result.rankings,
        'strategy_names': result.strategy_names,
        'match_matrix': result.match_matrix.tolist(),
        'total_matches': result.total_matches
    })
