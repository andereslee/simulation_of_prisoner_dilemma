"""
博弈API模块
"""

from flask import Blueprint, jsonify, request
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from core.game import Game, RepeatedGame, ProbabilisticGame
from core.payoff import PayoffMatrix

bp = Blueprint('game', __name__)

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


@bp.route('/single', methods=['POST'])
def single_round():
    data = request.json
    strategy1_name = data.get('strategy1')
    strategy2_name = data.get('strategy2')
    
    strategy_map = get_strategy_map()
    
    if strategy1_name not in strategy_map or strategy2_name not in strategy_map:
        return jsonify({'error': 'Invalid strategy name'}), 400
    
    s1 = strategy_map[strategy1_name]()
    s2 = strategy_map[strategy2_name]()
    
    game = Game()
    result = game.play(s1, s2)
    
    return jsonify({
        'strategy1': s1.name,
        'strategy2': s2.name,
        'action1': result.action1,
        'action2': result.action2,
        'payoff1': result.payoff1,
        'payoff2': result.payoff2
    })


@bp.route('/repeated', methods=['POST'])
def repeated_round():
    data = request.json
    strategy1_name = data.get('strategy1')
    strategy2_name = data.get('strategy2')
    rounds = data.get('rounds', 100)
    
    strategy_map = get_strategy_map()
    
    if strategy1_name not in strategy_map or strategy2_name not in strategy_map:
        return jsonify({'error': 'Invalid strategy name'}), 400
    
    s1 = strategy_map[strategy1_name]()
    s2 = strategy_map[strategy2_name]()
    
    game = RepeatedGame(rounds=rounds)
    result = game.play(s1, s2)
    
    return jsonify({
        'strategy1': s1.name,
        'strategy2': s2.name,
        'rounds': result.rounds,
        'total_payoff1': result.total_payoff1,
        'total_payoff2': result.total_payoff2,
        'cooperation_rate1': result.cooperation_rate1,
        'cooperation_rate2': result.cooperation_rate2,
        'history': result.history
    })


@bp.route('/probabilistic', methods=['POST'])
def probabilistic_round():
    data = request.json
    strategy1_name = data.get('strategy1')
    strategy2_name = data.get('strategy2')
    continuation_prob = data.get('continuation_prob', 0.9)
    discount_factor = data.get('discount_factor', 1.0)
    
    strategy_map = get_strategy_map()
    
    if strategy1_name not in strategy_map or strategy2_name not in strategy_map:
        return jsonify({'error': 'Invalid strategy name'}), 400
    
    s1 = strategy_map[strategy1_name]()
    s2 = strategy_map[strategy2_name]()
    
    game = ProbabilisticGame(
        continuation_prob=continuation_prob,
        discount_factor=discount_factor
    )
    result = game.play(s1, s2)
    
    return jsonify({
        'strategy1': s1.name,
        'strategy2': s2.name,
        'rounds': result.rounds,
        'total_payoff1': result.total_payoff1,
        'total_payoff2': result.total_payoff2,
        'cooperation_rate1': result.cooperation_rate1,
        'cooperation_rate2': result.cooperation_rate2,
        'history': result.history
    })
