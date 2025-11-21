import { useState } from "react";   
import axios from 'axios'

function UploadCsv(){

    const [file,setFile] = useState(null)
    const [loading,setLoading] = useState(false)
    const [message,setMessage] = useState('')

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
            setMessage('Upload Successful',response.data.message);
            console.log('server response',response.data);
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
    </div>
    );

}
export default UploadCsv;