import { useState } from "react";   
import axios from 'axios'
import StatsCard from "./StatsCard";

function UploadCsv(){

    const [file,setFile] = useState(null)
    const [loading,setLoading] = useState(false)
    const [message,setMessage] = useState('')
    const [stats,setStats] = useState(null)

    const handleFileChange = (e)=>{
        const selectedFile = e.target.files[0];
        setFile(selectedFile);
        console.log("file selected", selectedFile?.name);
    };

    const handleUpload = async ()=>{
        if(!file){
            setMessage('Please select a file ');
            return;
        }

        setLoading(true);
        setMessage('');

        const formData = new FormData();
        formData.append('file',file);


        try {
            const response = await axios.post('http://localhost:8000/api/upload/',formData);
            setStats(response.data.stats);
            console.log('stats recieved');
            console.log(stats)
            setMessage('Upload Successful',response.data.message);
            console.log('server response',response.data);
            
            // Dispatch custom event to notify other components
            window.dispatchEvent(new Event('csvUploaded'));
            
        }catch(error){
            setMessage('Upload Error',response.message);
            console.log('upload error',error);
        }finally{
            setLoading(false);
        }
    };


    return(
    <div>
    <h2>Upload CSV</h2>
    <input type="file" onChange={handleFileChange} accept=".csv" />
    <button onClick={handleUpload} disabled={loading}>{loading? 'Uploading...':'Upload'}</button>
    {file && <p>Selected: {file.name}</p>}
    {message && <p style={{color:message.includes('failed')? 'red' : 'green'}}>
        {message}
        </p>}
                {stats && (
                <div>
                    <h3>Upload Summary</h3>
                    
                    <div className="stats-cards">
                        <StatsCard label="Total Equipment" value={stats.total_count} />
                        <StatsCard label="Avg Flowrate" value={stats.avg_flowrate.toFixed(2)} />
                        <StatsCard label="Avg Pressure" value={stats.avg_pressure.toFixed(2)} />
                        <StatsCard label="Avg Temperature" value={stats.avg_temperature.toFixed(2)} />
                    </div>
                    
                    <div>
                        <h4>Equipment Type Distribution</h4>
                        <ul style={{ listStyle: 'none', padding: 0 }}>
                            {Object.entries(stats.type_distribution).map(([type, count]) => (
                                <li key={type}>{type}: {count}</li>
                            ))}
                        </ul>
                    </div>
                </div>
            )}


    </div>
    );

}
export default UploadCsv;