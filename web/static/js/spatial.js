/**
 * 空间博弈模块JavaScript
 */

let spatialHistory = [];
let currentFrame = 0;
let animationInterval = null;
let isPlaying = false;

document.addEventListener('DOMContentLoaded', function() {
    const runButton = document.getElementById('runSpatial');
    const playBtn = document.getElementById('playBtn');
    const pauseBtn = document.getElementById('pauseBtn');
    const resetBtn = document.getElementById('resetBtn');
    
    if (runButton) {
        runButton.addEventListener('click', runSpatial);
    }
    
    if (playBtn) {
        playBtn.addEventListener('click', playAnimation);
    }
    
    if (pauseBtn) {
        pauseBtn.addEventListener('click', pauseAnimation);
    }
    
    if (resetBtn) {
        resetBtn.addEventListener('click', resetAnimation);
    }
});

async function runSpatial() {
    const gridSize = parseInt(document.getElementById('gridSize').value);
    const generations = parseInt(document.getElementById('generations').value);
    const initialCoopRate = parseFloat(document.getElementById('initialCoopRate').value);
    const neighborhoodType = document.getElementById('neighborhoodType').value;
    
    document.getElementById('spatialGrid').innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    document.getElementById('coopRateChart').innerHTML = '';
    
    disableAnimationControls();
    
    try {
        const result = await fetchAPI('/spatial/run', {
            method: 'POST',
            body: JSON.stringify({
                grid_size: gridSize,
                generations: generations,
                initial_cooperation_rate: initialCoopRate,
                neighborhood_type: neighborhoodType
            })
        });
        
        spatialHistory = result.history;
        currentFrame = 0;
        
        displaySpatialResults(result);
        enableAnimationControls();
    } catch (error) {
        alert('运行失败: ' + error.message);
    }
}

function displaySpatialResults(result) {
    renderGrid(result.final_grid);
    plotCooperationRateSpatial(result);
    updateStats(0, result.cooperation_rate_over_time[0]);
}

function renderGrid(grid) {
    const container = document.getElementById('spatialGrid');
    const size = grid.length;
    
    container.style.gridTemplateColumns = `repeat(${size}, 10px)`;
    container.innerHTML = '';
    
    for (let i = 0; i < size; i++) {
        for (let j = 0; j < size; j++) {
            const cell = document.createElement('div');
            cell.className = `grid-cell ${grid[i][j] === 1 ? 'cooperator' : 'defector'}`;
            container.appendChild(cell);
        }
    }
}

function plotCooperationRateSpatial(result) {
    const generations = result.cooperation_rate_over_time.map((_, i) => i);
    const coopRates = result.cooperation_rate_over_time;
    
    const trace = {
        x: generations,
        y: coopRates,
        type: 'scatter',
        mode: 'lines',
        name: '合作率',
        line: { color: colors.secondary, width: 2 }
    };
    
    const layout = {
        title: '合作率变化',
        xaxis: { title: '世代' },
        yaxis: { title: '合作率', range: [0, 1] },
        margin: { t: 50, r: 30, b: 50, l: 60 }
    };
    
    Plotly.newPlot('coopRateChart', [trace], layout, chartConfig);
}

function updateStats(generation, coopRate) {
    document.getElementById('currentGen').textContent = generation;
    document.getElementById('currentCoopRate').textContent = (coopRate * 100).toFixed(1) + '%';
}

function enableAnimationControls() {
    document.getElementById('playBtn').disabled = false;
    document.getElementById('pauseBtn').disabled = false;
    document.getElementById('resetBtn').disabled = false;
}

function disableAnimationControls() {
    document.getElementById('playBtn').disabled = true;
    document.getElementById('pauseBtn').disabled = true;
    document.getElementById('resetBtn').disabled = true;
}

function playAnimation() {
    if (isPlaying) return;
    isPlaying = true;
    
    const speed = 11 - document.getElementById('speedSlider').value;
    
    animationInterval = setInterval(() => {
        if (currentFrame >= spatialHistory.length - 1) {
            pauseAnimation();
            return;
        }
        
        currentFrame++;
        renderGrid(spatialHistory[currentFrame]);
        
        const coopRate = calculateCooperationRate(spatialHistory[currentFrame]);
        updateStats(currentFrame, coopRate);
    }, speed * 50);
}

function pauseAnimation() {
    isPlaying = false;
    if (animationInterval) {
        clearInterval(animationInterval);
        animationInterval = null;
    }
}

function resetAnimation() {
    pauseAnimation();
    currentFrame = 0;
    
    if (spatialHistory.length > 0) {
        renderGrid(spatialHistory[0]);
        const coopRate = calculateCooperationRate(spatialHistory[0]);
        updateStats(0, coopRate);
    }
}

function calculateCooperationRate(grid) {
    let total = 0;
    let cooperators = 0;
    
    for (let i = 0; i < grid.length; i++) {
        for (let j = 0; j < grid[i].length; j++) {
            total++;
            if (grid[i][j] === 1) cooperators++;
        }
    }
    
    return cooperators / total;
}
