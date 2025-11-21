import { useState } from "react";
import axios from "axios";

function DataTable() {

    const [data,setData] = useState([]);
    const [loading,setLoading] = useState(false);
    const [error,setError] = useState('');

    const fetchData = async ()=>{
        setLoading(true);
        setError('');

        try{
            const response = await axios.get('http://localhost:8000/api/data/');
            setData(response.data);
            console.log('Fetched Data', response.data);
        }catch(er){
            setError('Fetching failed ' + er.message);
            console.log('error', er);
        }finally{
            setLoading(false);
        }
    }

    return(
        <div>
            <h2>Data Table</h2>
            <button onClick={fetchData} disabled={loading}>{loading? 'loading...' : 'Fetch Data'}</button>
            {error &&   <p style={{color: 'red'}}>{error}</p>}

            {data.length > 0 && (<table border='1'>
                <thead>
                    <tr>
                        <th>Equipment Name</th>
                        <th>Type</th>
                        <th>Flowrate</th>
                        <th>Pressure</th>
                        <th>Temperature</th>
                    </tr>
                </thead>

                <tbody>
                    {data.map((equipment)=>(
                        <tr key={equipment.id}>
                            <td>{equipment.equipment_name}</td>
                            <td>{equipment.equipment_type}</td>
                            <td>{equipment.flowrate}</td>
                            <td>{equipment.pressure}</td>
                            <td>{equipment.temperature}</td>
                            
                        </tr>

                    ))}
                </tbody>
            </table>)}
        </div>
    );
    
}
export default DataTable;