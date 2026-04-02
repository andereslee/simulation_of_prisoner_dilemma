"""
空间博弈API模块
"""

from flask import Blueprint, jsonify, request
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from core.spatial import SpatialGame, NetworkGame, NeighborhoodType, NetworkType

bp = Blueprint('spatial', __name__)


@bp.route('/run', methods=['POST'])
def run_spatial():
    data = request.json
    grid_size = data.get('grid_size', 50)
    generations = data.get('generations', 100)
    initial_cooperation_rate = data.get('initial_cooperation_rate', 0.5)
    neighborhood_type = data.get('neighborhood_type', 'moore')
    
    neigh_type = NeighborhoodType.MOORE if neighborhood_type == 'moore' else NeighborhoodType.VON_NEUMANN
    
    game = SpatialGame(
        grid_size=grid_size,
        neighborhood_type=neigh_type
    )
    
    result = game.run(
        generations=generations,
        initial_cooperation_rate=initial_cooperation_rate
    )
    
    return jsonify({
        'generations': result.generations,
        'history': [g.tolist() for g in result.history],
        'cooperation_rate_over_time': result.cooperation_rate_over_time,
        'final_grid': result.final_grid.tolist()
    })


@bp.route('/network', methods=['POST'])
def run_network():
    data = request.json
    network_type = data.get('network_type', 'grid')
    num_nodes = data.get('num_nodes', 400)
    generations = data.get('generations', 100)
    initial_cooperation_rate = data.get('initial_cooperation_rate', 0.5)
    
    network_type_map = {
        'grid': NetworkType.GRID,
        'random': NetworkType.RANDOM,
        'small_world': NetworkType.SMALL_WORLD,
        'scale_free': NetworkType.SCALE_FREE
    }
    
    net_type = network_type_map.get(network_type, NetworkType.GRID)
    
    try:
        game = NetworkGame(
            network_type=net_type,
            num_nodes=num_nodes
        )
        
        result = game.run(
            generations=generations,
            initial_cooperation_rate=initial_cooperation_rate
        )
        
        return jsonify(result)
    except ImportError:
        return jsonify({'error': 'NetworkX not installed'}), 500
