"""
演化博弈API模块
"""

from flask import Blueprint, jsonify, request
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from core.evolution import Evolution, InvasionAnalysis, MoranProcess

bp = Blueprint('evolution', __name__)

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
def run_evolution():
    data = request.json
    strategy_names = data.get('strategies', [])
    initial_distribution = data.get('initial_distribution', None)
    population_size = data.get('population_size', 100)
    generations = data.get('generations', 200)
    mutation_rate = data.get('mutation_rate', 0.01)
    rounds_per_generation = data.get('rounds_per_generation', 50)
    
    strategy_map = get_strategy_map()
    
    strategy_classes = []
    for name in strategy_names:
        if name in strategy_map:
            strategy_classes.append(strategy_map[name])
    
    if len(strategy_classes) < 2:
        return jsonify({'error': 'Need at least 2 strategies'}), 400
    
    evolution = Evolution(
        population_size=population_size,
        generations=generations,
        mutation_rate=mutation_rate,
        rounds_per_generation=rounds_per_generation
    )
    
    result = evolution.run(strategy_classes, initial_distribution)
    
    return jsonify({
        'generations': result.generations,
        'history': result.history,
        'final_distribution': result.final_distribution,
        'cooperation_rate_over_time': result.cooperation_rate_over_time
    })


@bp.route('/invasion', methods=['POST'])
def invasion_analysis():
    data = request.json
    resident_strategy = data.get('resident_strategy')
    invader_strategy = data.get('invader_strategy')
    invader_fraction = data.get('invader_fraction', 0.1)
    
    strategy_map = get_strategy_map()
    
    if resident_strategy not in strategy_map or invader_strategy not in strategy_map:
        return jsonify({'error': 'Invalid strategy name'}), 400
    
    analysis = InvasionAnalysis()
    result = analysis.analyze(
        strategy_map[resident_strategy],
        strategy_map[invader_strategy],
        invader_fraction
    )
    
    return jsonify(result)


@bp.route('/moran', methods=['POST'])
def moran_process():
    data = request.json
    strategy_names = data.get('strategies', [])
    initial_counts = data.get('initial_counts', [])
    population_size = data.get('population_size', 50)
    
    strategy_map = get_strategy_map()
    
    strategy_classes = []
    for name in strategy_names:
        if name in strategy_map:
            strategy_classes.append(strategy_map[name])
    
    if len(strategy_classes) != len(initial_counts):
        return jsonify({'error': 'Strategy count mismatch'}), 400
    
    moran = MoranProcess(population_size=population_size)
    result = moran.run(strategy_classes, initial_counts)
    
    return jsonify(result)
