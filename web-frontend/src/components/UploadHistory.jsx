import { useState } from 'react';
import axios from 'axios';

function UploadHistory() {
    const [history, setHistory] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    const fetchHistory = async () => {
        setLoading(true);
        setError('');

        try {
            const response = await axios.get('http://localhost:8000/api/history/');
            setHistory(response.data);
            console.log(response.data);
        } catch (err) {
            setError('Could not load history');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div>
            <button onClick={fetchHistory} disabled={loading}>
                {loading ? 'Loading...' : 'View Upload History'}
            </button>
            
            {error && <p style={{color: 'red'}}>{error}</p>}

            {history.length > 0 && (
                <div>
                    <h2>Upload History (Last 5)</h2>
                    
                    {history.map((record, index) => (
                        <div key={record.id} style={{border: '1px solid #ccc', padding: '15px', marginBottom: '10px', borderRadius: '5px'}}>
                            <h3>Upload #{history.length - index}</h3>
                            <p><strong>Date:</strong> {record.upload_date}</p>
                            <p><strong>Total Equipment:</strong> {record.total_count}</p>
                            <p><strong>Avg Flowrate:</strong> {record.avg_flowrate.toFixed(2)}</p>
                            <p><strong>Avg Pressure:</strong> {record.avg_pressure.toFixed(2)}</p>
                            <p><strong>Avg Temperature:</strong> {record.avg_temperature.toFixed(2)}</p>
                            
                            <div>
                                <strong>Type Distribution:</strong>
                                <ul style={{listStyle: 'none', padding: 0}}>
                                    {Object.entries(record.type_distribution).map(([type, count]) => (
                                        <li key={type}>{type}: {count}</li>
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
