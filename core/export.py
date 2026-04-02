"""
数据导出模块

该模块提供了实验数据的导出功能，支持：
- CSV导出
- JSON导出
- 图表导出
"""

import json
import csv
import os
from typing import Dict, List, Any, Optional
from datetime import datetime


class DataExporter:
    """数据导出器
    
    支持多种格式的数据导出。
    
    Example:
        >>> exporter = DataExporter()
        >>> exporter.to_csv(data, 'output.csv')
        >>> exporter.to_json(data, 'output.json')
    """
    
    def __init__(self, output_dir: str = "data/exports"):
        """
        初始化导出器
        
        Args:
            output_dir (str): 输出目录
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def to_csv(
        self,
        data: List[Dict],
        filename: str,
        fieldnames: Optional[List[str]] = None
    ) -> str:
        """
        导出为CSV文件
        
        Args:
            data (List[Dict]): 数据列表
            filename (str): 文件名
            fieldnames (List[str], optional): 字段名列表
        
        Returns:
            str: 文件路径
        """
        if not data:
            raise ValueError("数据为空")
        
        filepath = os.path.join(self.output_dir, filename)
        
        if fieldnames is None:
            fieldnames = list(data[0].keys())
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        
        return filepath
    
    def to_json(
        self,
        data: Any,
        filename: str,
        indent: int = 2
    ) -> str:
        """
        导出为JSON文件
        
        Args:
            data (Any): 数据
            filename (str): 文件名
            indent (int): 缩进空格数
        
        Returns:
            str: 文件路径
        """
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
        
        return filepath
    
    def export_game_result(
        self,
        result: Any,
        prefix: str = "game"
    ) -> Dict[str, str]:
        """
        导出博弈结果
        
        Args:
            result: 博弈结果对象
            prefix (str): 文件名前缀
        
        Returns:
            Dict[str, str]: 导出的文件路径
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        paths = {}
        
        if hasattr(result, 'history'):
            history_data = []
            for h in result.history:
                history_data.append({
                    'round': h.get('round', 0),
                    'action1': h.get('action1', ''),
                    'action2': h.get('action2', ''),
                    'payoff1': h.get('payoff1', 0),
                    'payoff2': h.get('payoff2', 0),
                    'cumulative_payoff1': h.get('cumulative_payoff1', 0),
                    'cumulative_payoff2': h.get('cumulative_payoff2', 0)
                })
            
            csv_path = self.to_csv(
                history_data,
                f"{prefix}_history_{timestamp}.csv"
            )
            paths['history_csv'] = csv_path
        
        if hasattr(result, 'to_dict'):
            json_path = self.to_json(
                result.to_dict(),
                f"{prefix}_result_{timestamp}.json"
            )
            paths['result_json'] = json_path
        
        return paths
    
    def export_tournament_result(
        self,
        result: Any,
        prefix: str = "tournament"
    ) -> Dict[str, str]:
        """
        导出锦标赛结果
        
        Args:
            result: 锦标赛结果对象
            prefix (str): 文件名前缀
        
        Returns:
            Dict[str, str]: 导出的文件路径
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        paths = {}
        
        rankings_data = []
        for r in result.rankings:
            rankings_data.append({
                'rank': r['rank'],
                'strategy': r['strategy'],
                'score': r['score']
            })
        
        csv_path = self.to_csv(
            rankings_data,
            f"{prefix}_rankings_{timestamp}.csv"
        )
        paths['rankings_csv'] = csv_path
        
        if hasattr(result, 'to_dict'):
            json_path = self.to_json(
                result.to_dict(),
                f"{prefix}_result_{timestamp}.json"
            )
            paths['result_json'] = json_path
        
        return paths
    
    def export_evolution_result(
        self,
        result: Any,
        prefix: str = "evolution"
    ) -> Dict[str, str]:
        """
        导出演化结果
        
        Args:
            result: 演化结果对象
            prefix (str): 文件名前缀
        
        Returns:
            Dict[str, str]: 导出的文件路径
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        paths = {}
        
        evolution_data = []
        for h in result.history:
            row = {'generation': h['generation']}
            row.update(h['distribution'])
            evolution_data.append(row)
        
        csv_path = self.to_csv(
            evolution_data,
            f"{prefix}_history_{timestamp}.csv"
        )
        paths['history_csv'] = csv_path
        
        if hasattr(result, 'to_dict'):
            json_path = self.to_json(
                result.to_dict(),
                f"{prefix}_result_{timestamp}.json"
            )
            paths['result_json'] = json_path
        
        return paths
    
    def export_spatial_result(
        self,
        result: Any,
        prefix: str = "spatial"
    ) -> Dict[str, str]:
        """
        导出空间博弈结果
        
        Args:
            result: 空间博弈结果对象
            prefix (str): 文件名前缀
        
        Returns:
            Dict[str, str]: 导出的文件路径
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        paths = {}
        
        coop_data = [
            {'generation': i, 'cooperation_rate': rate}
            for i, rate in enumerate(result.cooperation_rate_over_time)
        ]
        
        csv_path = self.to_csv(
            coop_data,
            f"{prefix}_cooperation_{timestamp}.csv"
        )
        paths['cooperation_csv'] = csv_path
        
        if hasattr(result, 'to_dict'):
            json_path = self.to_json(
                result.to_dict(),
                f"{prefix}_result_{timestamp}.json"
            )
            paths['result_json'] = json_path
        
        return paths
    
    def export_society_result(
        self,
        result: Any,
        prefix: str = "society"
    ) -> Dict[str, str]:
        """
        导出人工社会结果
        
        Args:
            result: 人工社会结果对象
            prefix (str): 文件名前缀
        
        Returns:
            Dict[str, str]: 导出的文件路径
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        paths = {}
        
        society_data = [
            {
                'step': i,
                'population': result.population_history[i],
                'avg_wealth': result.wealth_history[i],
                'cooperation_rate': result.cooperation_history[i],
                'gini_coefficient': result.gini_history[i]
            }
            for i in range(len(result.population_history))
        ]
        
        csv_path = self.to_csv(
            society_data,
            f"{prefix}_history_{timestamp}.csv"
        )
        paths['history_csv'] = csv_path
        
        if hasattr(result, 'to_dict'):
            json_path = self.to_json(
                result.to_dict(),
                f"{prefix}_result_{timestamp}.json"
            )
            paths['result_json'] = json_path
        
        return paths
