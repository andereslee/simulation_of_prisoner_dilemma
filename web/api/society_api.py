"""
人工社会API模块
"""

from flask import Blueprint, jsonify, request
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from core.society import ArtificialSociety

bp = Blueprint('society', __name__)

_strategy_map = None

def get_strategy_map():
    global _strategy_map
    if _strategy_map is None:
        from strategies import (
            AlwaysCooperate, AlwaysDefect,
            TitForTat, GenerousTitForTat
        )
        _strategy_map = {
            'AlwaysCooperate': AlwaysCooperate,
            'AlwaysDefect': AlwaysDefect,
            'TitForTat': TitForTat,
            'GenerousTitForTat': GenerousTitForTat
        }
    return _strategy_map


@bp.route('/run', methods=['POST'])
def run_society():
    data = request.json
    strategy_names = data.get('strategies', ['AlwaysCooperate', 'AlwaysDefect', 'TitForTat'])
    grid_size = data.get('grid_size', 50)
    initial_population = data.get('initial_population', 200)
    steps = data.get('steps', 200)
    wealth_threshold_reproduce = data.get('wealth_threshold_reproduce', 20.0)
    learning_prob = data.get('learning_prob', 0.1)
    
    strategy_map = get_strategy_map()
    
    strategy_classes = []
    for name in strategy_names:
        if name in strategy_map:
            strategy_classes.append(strategy_map[name])
    
    if len(strategy_classes) == 0:
        strategy_classes = [strategy_map['AlwaysCooperate'], strategy_map['AlwaysDefect'], strategy_map['TitForTat']]
    
    society = ArtificialSociety(
        grid_size=grid_size,
        initial_population=initial_population,
        wealth_threshold_reproduce=wealth_threshold_reproduce,
        learning_prob=learning_prob
    )
    
    result = society.run(steps=steps, strategy_classes=strategy_classes)
    
    return jsonify({
        'steps': result.steps,
        'population_history': result.population_history,
        'wealth_history': result.wealth_history,
        'cooperation_history': result.cooperation_history,
        'gini_history': result.gini_history,
        'final_agents': result.final_agents[:100]
    })
