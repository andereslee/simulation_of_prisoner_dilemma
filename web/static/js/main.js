/**
 * 主JavaScript文件
 */

const API_BASE = '/api';

// 工具函数
function showLoading(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    }
}

function hideLoading(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.innerHTML = '';
    }
}

async function fetchAPI(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
            },
            ...options
        });
        
        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(errorData.error || `HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// 图表配置
const chartConfig = {
    responsive: true,
    displayModeBar: true,
    modeBarButtonsToRemove: ['lasso2d', 'select2d'],
    displaylogo: false
};

// 颜色配置
const colors = {
    primary: '#3498db',
    secondary: '#2ecc71',
    danger: '#e74c3c',
    warning: '#f39c12',
    purple: '#9b59b6',
    teal: '#1abc9c',
    orange: '#e67e22',
    pink: '#e91e63',
    indigo: '#3f51b5',
    cyan: '#00bcd4'
};

// 策略颜色映射
const strategyColors = {
    'Always Cooperate': colors.secondary,
    'Always Defect': colors.danger,
    'Tit for Tat': colors.primary,
    'Generous Tit for Tat': colors.teal,
    'Suspicious Tit for Tat': colors.orange,
    'Tit for Two Tats': colors.purple,
    'Grudger': colors.warning,
    'Joss': colors.pink,
    'Random': colors.cyan,
    'AlwaysCooperate': colors.secondary,
    'AlwaysDefect': colors.danger,
    'TitForTat': colors.primary,
    'GenerousTitForTat': colors.teal,
    'SuspiciousTitForTat': colors.orange,
    'TitForTwoTats': colors.purple,
    'Grudger': colors.warning,
    'Joss': colors.pink,
    'Random': colors.cyan
};

// 初始化
document.addEventListener('DOMContentLoaded', function() {
    console.log('囚徒困境模拟系统已加载');
});
