import { useState } from "react";   
import axios from 'axios'
import StatsCard from "./StatsCard";
import { API_BASE_URL } from '../config'
import '../styles/Upload.css'

function UploadCsv({ onUploadSuccess }) {

    const [file,setFile] = useState(null)
    const [loading,setLoading] = useState(false)
    const [message,setMessage] = useState('')
    const [stats,setStats] = useState(null)

    const handleFileChange = (e)=>{
        setFile(e.target.files[0]);
    };

    const handleUpload = async ()=>{
        if (!file) {
            setMessage('Please select a file');
            return;
        }

        setLoading(true);
        setMessage('');

        const formData = new FormData();
        formData.append('file',file);

        try {
            const token = sessionStorage.getItem('token')
            const response = await axios.post(`${API_BASE_URL}/upload/`, formData, {
                headers: {
                    'Authorization': `Token ${token}`
                }
            });
            
            setStats(response.data.stats);
            setMessage('Upload successful!');
            
            if (onUploadSuccess) {
                onUploadSuccess();
            }
            
            window.dispatchEvent(new Event('csvUploaded'));
        } catch (error) {
            setMessage('Upload failed. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="upload-section">
            <h2>Upload CSV File</h2>
            
            <div className="upload-controls">
                <input 
                    type="file" 
                    onChange={handleFileChange} 
                    accept=".csv"
                    className="file-input"
                />
                <button 
                    onClick={handleUpload} 
                    disabled={loading}
                    className="upload-btn"
                >
                    {loading ? 'Uploading...' : 'Upload'}
                </button>
            </div>

            {file && <p className="file-name">Selected: {file.name}</p>}
            
            {message && (
                <p className={message.includes('failed') ? 'error-msg' : 'success-msg'}>
                    {message}
                </p>
            )}

            {stats && (
                <div className="upload-summary">
                    <h3>Upload Summary</h3>
                    
                    <div className="stats-grid">
                        <StatsCard label="Total Equipment" value={stats.total_count} />
                        <StatsCard label="Avg Flowrate" value={stats.avg_flowrate.toFixed(2)} />
                        <StatsCard label="Avg Pressure" value={stats.avg_pressure.toFixed(2)} />
                        <StatsCard label="Avg Temperature" value={stats.avg_temperature.toFixed(2)} />
                    </div>
                    
                    <div className="type-distribution">
                        <h4>Equipment Types</h4>
                        <ul>
                            {Object.entries(stats.type_distribution).map(([type, count]) => (
                                <li key={type}>
                                    <span className="type-name">{type}</span>
                                    <span className="type-count">{count}</span>
                                </li>
                            ))}
                        </ul>
                    </div>
                </div>
            )}
        </div>
    )
}

export default UploadCsv;