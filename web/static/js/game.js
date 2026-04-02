/**
 * 博弈模块JavaScript
 */

document.addEventListener('DOMContentLoaded', function() {
    const useProbabilisticCheckbox = document.getElementById('useProbabilistic');
    const probabilisticOptions = document.querySelector('.probabilistic-options');
    
    if (useProbabilisticCheckbox && probabilisticOptions) {
        useProbabilisticCheckbox.addEventListener('change', function() {
            probabilisticOptions.style.display = this.checked ? 'block' : 'none';
        });
    }
    
    const runButton = document.getElementById('runGame');
    if (runButton) {
        runButton.addEventListener('click', runGame);
    }
});

async function runGame() {
    const strategy1 = document.getElementById('strategy1').value;
    const strategy2 = document.getElementById('strategy2').value;
    const rounds = parseInt(document.getElementById('rounds').value);
    const useProbabilistic = document.getElementById('useProbabilistic').checked;
    
    document.getElementById('resultSummary').style.display = 'grid';
    document.getElementById('payoffChart').innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    document.getElementById('actionChart').innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    
    try {
        let endpoint = useProbabilistic ? '/game/probabilistic' : '/game/repeated';
        let body = {
            strategy1: strategy1,
            strategy2: strategy2,
            rounds: rounds
        };
        
        if (useProbabilistic) {
            body.continuation_prob = parseFloat(document.getElementById('continuationProb').value);
        }
        
        const result = await fetchAPI(endpoint, {
            method: 'POST',
            body: JSON.stringify(body)
        });
        
        console.log('Game result:', result);
        displayResults(result);
    } catch (error) {
        console.error('Game error:', error);
        document.getElementById('payoffChart').innerHTML = '<p style="color:red">运行失败: ' + error.message + '</p>';
        document.getElementById('actionChart').innerHTML = '';
        alert('运行失败: ' + error.message);
    }
}

function displayResults(result) {
    if (!result) {
        document.getElementById('payoffChart').innerHTML = '<p>无结果数据</p>';
        return;
    }
    
    document.getElementById('totalRounds').textContent = result.rounds || 0;
    document.getElementById('payoff1').textContent = (result.total_payoff1 || 0).toFixed(1);
    document.getElementById('payoff2').textContent = (result.total_payoff2 || 0).toFixed(1);
    document.getElementById('coopRate1').textContent = ((result.cooperation_rate1 || 0) * 100).toFixed(1) + '%';
    document.getElementById('coopRate2').textContent = ((result.cooperation_rate2 || 0) * 100).toFixed(1) + '%';
    
    if (result.history && result.history.length > 0) {
        plotPayoffCurve(result);
        plotActionTimeline(result);
    } else {
        document.getElementById('payoffChart').innerHTML = '<p>无历史数据</p>';
        document.getElementById('actionChart').innerHTML = '<p>无历史数据</p>';
    }
}

function plotPayoffCurve(result) {
    // 先清空容器（包括加载动画）
    document.getElementById('payoffChart').innerHTML = '';
    
    const history = result.history;
    const rounds = history.map(h => h.round);
    const cumulative1 = history.map(h => h.cumulative_payoff1);
    const cumulative2 = history.map(h => h.cumulative_payoff2);
    
    const trace1 = {
        x: rounds,
        y: cumulative1,
        type: 'scatter',
        mode: 'lines',
        name: result.strategy1 || '策略1',
        line: { color: colors.primary, width: 2 }
    };
    
    const trace2 = {
        x: rounds,
        y: cumulative2,
        type: 'scatter',
        mode: 'lines',
        name: result.strategy2 || '策略2',
        line: { color: colors.danger, width: 2 }
    };
    
    const layout = {
        title: '累计收益曲线',
        xaxis: { title: '轮次' },
        yaxis: { title: '累计收益' },
        hovermode: 'x unified',
        margin: { t: 50, r: 30, b: 50, l: 60 }
    };
    
    Plotly.newPlot('payoffChart', [trace1, trace2], layout, chartConfig);
}

function plotActionTimeline(result) {
    // 先清空容器（包括加载动画）
    document.getElementById('actionChart').innerHTML = '';
    
    const history = result.history;
    const rounds = history.map(h => h.round);
    const actions1 = history.map(h => h.action1 === 'C' ? 1 : 0);
    const actions2 = history.map(h => h.action2 === 'C' ? 1 : 0);
    
    const trace1 = {
        x: rounds,
        y: actions1,
        type: 'scatter',
        mode: 'markers',
        name: result.strategy1 || '策略1',
        marker: {
            color: actions1.map(a => a === 1 ? colors.secondary : colors.danger),
            size: 6,
            symbol: 'circle'
        }
    };
    
    const trace2 = {
        x: rounds,
        y: actions2.map(a => a - 0.1),
        type: 'scatter',
        mode: 'markers',
        name: result.strategy2 || '策略2',
        marker: {
            color: actions2.map(a => a === 1 ? colors.secondary : colors.danger),
            size: 6,
            symbol: 'square'
        }
    };
    
    const layout = {
        title: '行为时间线 (●=合作, ■=背叛)',
        xaxis: { title: '轮次' },
        yaxis: {
            title: '行为',
            tickvals: [0, 1],
            ticktext: ['背叛', '合作'],
            range: [-0.2, 1.2]
        },
        hovermode: 'x unified',
        margin: { t: 50, r: 30, b: 50, l: 60 },
        showlegend: true
    };
    
    Plotly.newPlot('actionChart', [trace1, trace2], layout, chartConfig);
}
