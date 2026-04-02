/**
 * 演化博弈模块JavaScript
 */

document.addEventListener('DOMContentLoaded', function() {
    const runButton = document.getElementById('runEvolution');
    const invasionButton = document.getElementById('runInvasion');
    
    if (runButton) {
        runButton.addEventListener('click', runEvolution);
    }
    
    if (invasionButton) {
        invasionButton.addEventListener('click', runInvasion);
    }
});

async function runEvolution() {
    const strategiesStr = document.getElementById('strategies').value;
    const strategies = strategiesStr.split(',').map(s => s.trim()).filter(s => s);
    
    if (strategies.length < 2) {
        alert('请至少输入2个策略');
        return;
    }
    
    const populationSize = parseInt(document.getElementById('populationSize').value);
    const generations = parseInt(document.getElementById('generations').value);
    const mutationRate = parseFloat(document.getElementById('mutationRate').value);
    const roundsPerGen = parseInt(document.getElementById('roundsPerGen').value);
    
    document.getElementById('evolutionChart').innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    document.getElementById('cooperationChart').innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    
    try {
        const result = await fetchAPI('/evolution/run', {
            method: 'POST',
            body: JSON.stringify({
                strategies: strategies,
                population_size: populationSize,
                generations: generations,
                mutation_rate: mutationRate,
                rounds_per_generation: roundsPerGen
            })
        });
        
        console.log('Evolution result:', result);
        displayEvolutionResults(result);
    } catch (error) {
        console.error('Evolution error:', error);
        document.getElementById('evolutionChart').innerHTML = '<p style="color:red">运行失败: ' + error.message + '</p>';
        document.getElementById('cooperationChart').innerHTML = '';
        alert('运行失败: ' + error.message);
    }
}

function displayEvolutionResults(result) {
    if (!result || !result.history || result.history.length === 0) {
        document.getElementById('evolutionChart').innerHTML = '<p>无数据</p>';
        document.getElementById('cooperationChart').innerHTML = '<p>无数据</p>';
        return;
    }
    
    plotEvolutionChart(result);
    plotCooperationRate(result);
}

function plotEvolutionChart(result) {
    const history = result.history;
    const generations = history.map(h => h.generation);
    
    const distribution = {};
    history.forEach(h => {
        Object.keys(h.distribution).forEach(strategy => {
            if (!distribution[strategy]) {
                distribution[strategy] = [];
            }
            distribution[strategy].push(h.distribution[strategy]);
        });
    });
    
    const traces = Object.keys(distribution).map(strategy => ({
        x: generations,
        y: distribution[strategy],
        type: 'scatter',
        mode: 'lines',
        name: strategy,
        stackgroup: 'one',
        line: { color: strategyColors[strategy] || colors.primary }
    }));
    
    const layout = {
        title: '策略分布演化',
        xaxis: { title: '世代' },
        yaxis: { title: '比例', range: [0, 1] },
        hovermode: 'x unified',
        margin: { t: 50, r: 30, b: 50, l: 60 }
    };
    
    Plotly.newPlot('evolutionChart', traces, layout, chartConfig);
}

function plotCooperationRate(result) {
    // 先清空容器（包括加载动画）
    document.getElementById('cooperationChart').innerHTML = '';
    
    if (!result.cooperation_rate_over_time || result.cooperation_rate_over_time.length === 0) {
        document.getElementById('cooperationChart').innerHTML = '<p>无合作率数据</p>';
        return;
    }
    
    const generations = result.cooperation_rate_over_time.map((_, i) => i);
    const coopRates = result.cooperation_rate_over_time;
    
    const trace = {
        x: generations,
        y: coopRates,
        type: 'scatter',
        mode: 'lines',
        name: '合作率',
        line: { color: colors.secondary, width: 2 },
        fill: 'tozeroy'
    };
    
    const layout = {
        title: '合作率变化',
        xaxis: { title: '世代' },
        yaxis: { title: '合作率', range: [0, 1] },
        margin: { t: 50, r: 30, b: 50, l: 60 }
    };
    
    Plotly.newPlot('cooperationChart', [trace], layout, chartConfig);
}

async function runInvasion() {
    const residentStrategy = document.getElementById('residentStrategy').value;
    const invaderStrategy = document.getElementById('invaderStrategy').value;
    
    document.getElementById('invasionResult').style.display = 'block';
    document.getElementById('invasionDetails').innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    
    try {
        const result = await fetchAPI('/evolution/invasion', {
            method: 'POST',
            body: JSON.stringify({
                resident_strategy: residentStrategy,
                invader_strategy: invaderStrategy,
                invader_fraction: 0.1
            })
        });
        
        console.log('Invasion result:', result);
        displayInvasionResult(result);
    } catch (error) {
        console.error('Invasion error:', error);
        document.getElementById('invasionDetails').innerHTML = '<p style="color:red">运行失败: ' + error.message + '</p>';
        alert('运行失败: ' + error.message);
    }
}

function displayInvasionResult(result) {
    const details = document.getElementById('invasionDetails');
    
    if (!result) {
        details.innerHTML = '<p>无结果数据</p>';
        return;
    }
    
    const isSuccess = result.invasion_successful;
    const successColor = isSuccess ? '#2ecc71' : '#e74c3c';
    const successText = isSuccess ? '成功' : '失败';
    
    const finalFraction = result.final_invader_fraction !== undefined ? 
        (result.final_invader_fraction * 100).toFixed(1) + '%' : 'N/A';
    
    details.innerHTML = `
        <div class="result-summary">
            <div class="result-stat">
                <span class="stat-label">原住策略</span>
                <span class="stat-value">${result.resident_strategy || 'N/A'}</span>
            </div>
            <div class="result-stat">
                <span class="stat-label">入侵策略</span>
                <span class="stat-value">${result.invader_strategy || 'N/A'}</span>
            </div>
            <div class="result-stat">
                <span class="stat-label">初始比例</span>
                <span class="stat-value">${(result.initial_invader_fraction * 100).toFixed(1)}%</span>
            </div>
            <div class="result-stat">
                <span class="stat-label">最终比例</span>
                <span class="stat-value">${finalFraction}</span>
            </div>
            <div class="result-stat">
                <span class="stat-label">入侵结果</span>
                <span class="stat-value" style="color: ${successColor}; font-weight: bold;">${successText}</span>
            </div>
        </div>
    `;
}
