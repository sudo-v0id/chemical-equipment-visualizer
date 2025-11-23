import { useState } from 'react';
import axios from 'axios';
import { API_BASE_URL } from '../config'
import '../styles/History.css'

function UploadHistory() {
    const [history, setHistory] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    const fetchHistory = async () => {
        setLoading(true);
        setError('');

        try {
            const token = sessionStorage.getItem('token')
            const response = await axios.get(`${API_BASE_URL}/history/`, {
                headers: { 'Authorization': `Token ${token}` }
            });
            setHistory(response.data);
        } catch (err) {
            setError('Could not load history');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="history-section">
            <h2>Upload History</h2>
            
            <button onClick={fetchHistory} disabled={loading} className="load-history-btn">
                {loading ? 'Loading...' : 'View Upload History'}
            </button>
            
            {error && <p className="error-msg">{error}</p>}

            {history.length > 0 && (
                <div className="history-list">
                    
                    {history.map((record, index) => (
                        <div key={record.id} className="history-card">
                            <h3>Upload #{history.length - index}</h3>
                            <div className="history-info">
                            <p><strong>Date:</strong> {record.upload_date}</p>
                            <p><strong>Total Equipment:</strong> {record.total_count}</p>
                            <p><strong>Avg Flowrate:</strong> {record.avg_flowrate.toFixed(2)}</p>
                            <p><strong>Avg Pressure:</strong> {record.avg_pressure.toFixed(2)}</p>
                            <p><strong>Avg Temperature:</strong> {record.avg_temperature.toFixed(2)}</p>
                            </div>
                            
                            <div className="type-dist">
                                <strong>Type Distribution:</strong>
                                <ul>
                                    {Object.entries(record.type_distribution).map(([type, count]) => (
                                        <li key={type}>
                                            <span>{type}:</span> {count}
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}

export default UploadHistory;
