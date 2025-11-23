import { useEffect, useState } from 'react';
import axios from 'axios';
import { API_BASE_URL } from '../config'
import '../styles/Visualization.css'
import {
    Chart as ChartJS,
    CategoryScale,
    LinearScale,
    BarElement,
    Title,
    Tooltip,
    Legend,
    ArcElement,
} from 'chart.js';
import { Bar, Pie } from 'react-chartjs-2';

ChartJS.register(
    CategoryScale,
    LinearScale,
    BarElement,
    Title,
    Tooltip,
    Legend,
    ArcElement
);

const CHART_COLORS = {
    red: 'rgba(255, 99, 132, 0.6)',
    blue: 'rgba(54, 162, 235, 0.6)',
    yellow: 'rgba(255, 206, 86, 0.6)',
    teal: 'rgba(75, 192, 192, 0.6)',
    purple: 'rgba(153, 102, 255, 0.6)',
    orange: 'rgba(255, 159, 64, 0.6)',
};

function DataVisualization() {
    const [data, setData] = useState([]);
    const [showCharts, setShowCharts] = useState(false);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    useEffect(() => {
        const handleUploadSuccess = () => {
            fetchEquipmentData();
            setShowCharts(true);
        };

        window.addEventListener('csvUploaded', handleUploadSuccess);
        return () => window.removeEventListener('csvUploaded', handleUploadSuccess);
    }, []);

    async function fetchEquipmentData() {
        setLoading(true);
        setError('');

        try {
            const token = sessionStorage.getItem('token')
            const response = await axios.get(`${API_BASE_URL}/data/`, {
                headers: {
                    'Authorization': `Token ${token}`
                }
            });
            setData(response.data);
        } catch (err) {
            setError('Could not load data');
        } finally {
            setLoading(false);
        }
    }

    function calculateTypeDistribution() {
        const distribution = {};
        
        data.forEach(equipment => {
            const type = equipment.equipment_type;
            if (!distribution[type]) {
                distribution[type] = 0;
            }
            distribution[type]++;
        });

        const colorArray = Object.values(CHART_COLORS);

        return {
            labels: Object.keys(distribution),
            datasets: [{
                label: 'Equipment Count',
                data: Object.values(distribution),
                backgroundColor: colorArray,
                borderColor: colorArray.map(c => c.replace('0.6', '1')),
                borderWidth: 1,
            }]
        };
    }

    function calculateAverageMetrics() {
        const metrics = {};
        
        data.forEach(item => {
            const type = item.equipment_type;
            if (!metrics[type]) {
                metrics[type] = {
                    flowrate: [],
                    pressure: [],
                    temperature: []
                };
            }
            metrics[type].flowrate.push(item.flowrate);
            metrics[type].pressure.push(item.pressure);
            metrics[type].temperature.push(item.temperature);
        });

        const types = Object.keys(metrics);
        
        const avg = (arr) => arr.reduce((a, b) => a + b, 0) / arr.length;

        return {
            labels: types,
            datasets: [
                {
                    label: 'Avg Flowrate',
                    data: types.map(t => avg(metrics[t].flowrate)),
                    backgroundColor: CHART_COLORS.blue,
                },
                {
                    label: 'Avg Pressure',
                    data: types.map(t => avg(metrics[t].pressure)),
                    backgroundColor: CHART_COLORS.red,
                },
                {
                    label: 'Avg Temperature',
                    data: types.map(t => avg(metrics[t].temperature)),
                    backgroundColor: CHART_COLORS.teal,
                }
            ]
        };
    }

    const commonOptions = {
        responsive: true,
        plugins: {
            legend: {
                position: 'top',
            },
        },
    };

    if (!showCharts) {
        return (
            <div className="visualization-section">
                <h2>Data Visualizations</h2>
                <p className="placeholder-text">Upload a CSV file to see visualizations</p>
            </div>
        );
    }

    if (loading) return <div className="loading">Loading visualizations...</div>;
    
    if (error) return <div className="error-msg">{error}</div>;
    
    if (!data || data.length === 0) return <div className="no-data">No data available</div>;

    return (
        <div className="visualization-section">
            <h2>Data Visualizations</h2>
            
            <div className="charts-container">
                <div className="chart-box">
                    <h3>Equipment Type Distribution</h3>
                    <Pie data={calculateTypeDistribution()} options={commonOptions} />
                </div>

                <div className="chart-box">
                    <h3>Average Metrics by Type</h3>
                    <Bar data={calculateAverageMetrics()} options={commonOptions} />
                </div>
            </div>

            <button onClick={fetchEquipmentData} className="refresh-btn">
                Refresh Data
            </button>
        </div>
    );
}

export default DataVisualization;