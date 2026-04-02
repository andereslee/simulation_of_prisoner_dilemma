/**
 * 锦标赛模块JavaScript
 */

document.addEventListener('DOMContentLoaded', function() {
    const runButton = document.getElementById('runTournament');
    if (runButton) {
        runButton.addEventListener('click', runTournament);
    }
});

async function runTournament() {
    const checkboxes = document.querySelectorAll('input[name="strategy"]:checked');
    const strategies = Array.from(checkboxes).map(cb => cb.value);
    
    if (strategies.length < 2) {
        alert('请至少选择2个策略');
        return;
    }
    
    const rounds = parseInt(document.getElementById('rounds').value);
    const noise = parseFloat(document.getElementById('noise').value);
    const repetitions = parseInt(document.getElementById('repetitions').value);
    
    document.getElementById('rankingsTable').style.display = 'none';
    document.getElementById('resultsChart').innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    document.getElementById('heatmapChart').innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    
    try {
        const result = await fetchAPI('/tournament/run', {
            method: 'POST',
            body: JSON.stringify({
                strategies: strategies,
                rounds: rounds,
                noise: noise,
                repetitions: repetitions
            })
        });
        
        console.log('Tournament result:', result);
        displayTournamentResults(result);
    } catch (error) {
        console.error('Tournament error:', error);
        document.getElementById('resultsChart').innerHTML = '<p style="color:red">运行失败: ' + error.message + '</p>';
        document.getElementById('heatmapChart').innerHTML = '';
        alert('运行失败: ' + error.message);
    }
}

function displayTournamentResults(result) {
    if (!result) {
        document.getElementById('resultsChart').innerHTML = '<p>无结果数据</p>';
        return;
    }
    
    if (result.rankings && result.rankings.length > 0) {
        displayRankings(result.rankings);
        plotRankingsChart(result.rankings);
    }
    
    if (result.match_matrix && result.strategy_names) {
        plotHeatmap(result);
    }
}

function displayRankings(rankings) {
    const tbody = document.getElementById('rankingsBody');
    tbody.innerHTML = '';
    
    rankings.forEach(r => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${r.rank}</td>
            <td>${r.strategy}</td>
            <td>${r.score.toFixed(1)}</td>
        `;
        tbody.appendChild(row);
    });
    
    document.getElementById('rankingsTable').style.display = 'block';
}

function plotRankingsChart(rankings) {
    // 先清空容器（包括加载动画）
    document.getElementById('resultsChart').innerHTML = '';
    
    const strategies = rankings.map(r => r.strategy);
    const scores = rankings.map(r => r.score);
    const barColors = strategies.map(s => strategyColors[s] || colors.primary);
    
    const trace = {
        x: strategies,
        y: scores,
        type: 'bar',
        marker: { color: barColors },
        text: scores.map(s => s.toFixed(1)),
        textposition: 'auto'
    };
    
    const layout = {
        title: '锦标赛排行榜',
        xaxis: { title: '策略' },
        yaxis: { title: '总分' },
        margin: { t: 50, r: 30, b: 100, l: 60 }
    };
    
    Plotly.newPlot('resultsChart', [trace], layout, chartConfig);
}

function plotHeatmap(result) {
    // 先清空容器（包括加载动画）
    document.getElementById('heatmapChart').innerHTML = '';
    
    const matrix = result.match_matrix;
    const names = result.strategy_names;
    
    const trace = {
        z: matrix,
        x: names,
        y: names,
        type: 'heatmap',
        colorscale: 'YlOrRd',
        hoverongaps: false
    };
    
    const layout = {
        title: '对阵得分热力图',
        xaxis: { title: '对手策略' },
        yaxis: { title: '己方策略' },
        margin: { t: 50, r: 100, b: 100, l: 100 }
    };
    
    Plotly.newPlot('heatmapChart', [trace], layout, chartConfig);
}
