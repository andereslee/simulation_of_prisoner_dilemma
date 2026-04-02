/**
 * 人工社会模块JavaScript
 */

document.addEventListener('DOMContentLoaded', function() {
    const runButton = document.getElementById('runSociety');
    if (runButton) {
        runButton.addEventListener('click', runSociety);
    }
});

async function runSociety() {
    const gridSize = parseInt(document.getElementById('gridSize').value);
    const initialPopulation = parseInt(document.getElementById('initialPopulation').value);
    const steps = parseInt(document.getElementById('steps').value);
    const strategiesStr = document.getElementById('strategies').value;
    const strategies = strategiesStr.split(',').map(s => s.trim()).filter(s => s);
    
    const charts = ['populationChart', 'wealthChart', 'cooperationChart', 'giniChart'];
    charts.forEach(id => {
        document.getElementById(id).innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    });
    
    try {
        const result = await fetchAPI('/society/run', {
            method: 'POST',
            body: JSON.stringify({
                grid_size: gridSize,
                initial_population: initialPopulation,
                steps: steps,
                strategies: strategies
            })
        });
        
        console.log('Society result:', result);
        displaySocietyResults(result);
    } catch (error) {
        console.error('Society error:', error);
        charts.forEach(id => {
            document.getElementById(id).innerHTML = '<p style="color:red">运行失败</p>';
        });
        alert('运行失败: ' + error.message);
    }
}

function displaySocietyResults(result) {
    if (!result) {
        const charts = ['populationChart', 'wealthChart', 'cooperationChart', 'giniChart'];
        charts.forEach(id => {
            document.getElementById(id).innerHTML = '<p>无结果数据</p>';
        });
        return;
    }
    
    plotPopulationChart(result);
    plotWealthChart(result);
    plotCooperationChart(result);
    plotGiniChart(result);
    updateFinalStats(result);
}

function plotPopulationChart(result) {
    // 先清空容器（包括加载动画）
    document.getElementById('populationChart').innerHTML = '';
    
    const steps = result.population_history.map((_, i) => i);
    
    const trace = {
        x: steps,
        y: result.population_history,
        type: 'scatter',
        mode: 'lines',
        name: '人口',
        line: { color: colors.primary, width: 2 },
        fill: 'tozeroy'
    };
    
    const layout = {
        title: '人口变化',
        xaxis: { title: '步数' },
        yaxis: { title: '人口数量' },
        margin: { t: 30, r: 20, b: 40, l: 50 }
    };
    
    Plotly.newPlot('populationChart', [trace], layout, chartConfig);
}

function plotWealthChart(result) {
    // 先清空容器（包括加载动画）
    document.getElementById('wealthChart').innerHTML = '';
    
    const steps = result.wealth_history.map((_, i) => i);
    
    const trace = {
        x: steps,
        y: result.wealth_history,
        type: 'scatter',
        mode: 'lines',
        name: '平均财富',
        line: { color: colors.warning, width: 2 },
        fill: 'tozeroy'
    };
    
    const layout = {
        title: '平均财富变化',
        xaxis: { title: '步数' },
        yaxis: { title: '平均财富' },
        margin: { t: 30, r: 20, b: 40, l: 50 }
    };
    
    Plotly.newPlot('wealthChart', [trace], layout, chartConfig);
}

function plotCooperationChart(result) {
    // 先清空容器（包括加载动画）
    document.getElementById('cooperationChart').innerHTML = '';
    
    const steps = result.cooperation_history.map((_, i) => i);
    
    const trace = {
        x: steps,
        y: result.cooperation_history,
        type: 'scatter',
        mode: 'lines',
        name: '合作率',
        line: { color: colors.secondary, width: 2 },
        fill: 'tozeroy'
    };
    
    const layout = {
        title: '合作率变化',
        xaxis: { title: '步数' },
        yaxis: { title: '合作率', range: [0, 1] },
        margin: { t: 30, r: 20, b: 40, l: 50 }
    };
    
    Plotly.newPlot('cooperationChart', [trace], layout, chartConfig);
}

function plotGiniChart(result) {
    // 先清空容器（包括加载动画）
    document.getElementById('giniChart').innerHTML = '';
    
    const steps = result.gini_history.map((_, i) => i);
    
    const trace = {
        x: steps,
        y: result.gini_history,
        type: 'scatter',
        mode: 'lines',
        name: '基尼系数',
        line: { color: colors.danger, width: 2 },
        fill: 'tozeroy'
    };
    
    const layout = {
        title: '基尼系数变化',
        xaxis: { title: '步数' },
        yaxis: { title: '基尼系数', range: [0, 1] },
        margin: { t: 30, r: 20, b: 40, l: 50 }
    };
    
    Plotly.newPlot('giniChart', [trace], layout, chartConfig);
}

function updateFinalStats(result) {
    const lastIdx = result.population_history.length - 1;
    
    document.getElementById('finalPopulation').textContent = result.population_history[lastIdx];
    document.getElementById('finalWealth').textContent = result.wealth_history[lastIdx].toFixed(2);
    document.getElementById('finalCooperation').textContent = (result.cooperation_history[lastIdx] * 100).toFixed(1) + '%';
    document.getElementById('finalGini').textContent = result.gini_history[lastIdx].toFixed(3);
}
