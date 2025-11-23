import { useState } from "react";
import axios from "axios";
import { API_BASE_URL } from '../config'
import '../styles/Table.css'

function DataTable() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const fetchData = async () => {
    setLoading(true);
    setError("");

    try {
      const token = sessionStorage.getItem('token')
      const response = await axios.get(`${API_BASE_URL}/data/`, {
        headers: {
          'Authorization': `Token ${token}`
        }
      });
      setData(response.data);
    } catch (er) {
      setError("Failed to load data");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="data-table-section">
      <h2>Equipment Data</h2>
      
      <button onClick={fetchData} disabled={loading} className="fetch-btn">
        {loading ? "Loading..." : "Load Data"}
      </button>
      
      {error && <p className="error-msg">{error}</p>}

      {data.length > 0 && (
        <div className="table-wrapper">
          <table className="data-table">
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
              {data.map((equipment) => (
                <tr key={equipment.id}>
                  <td>{equipment.equipment_name}</td>
                  <td>{equipment.equipment_type}</td>
                  <td>{equipment.flowrate}</td>
                  <td>{equipment.pressure}</td>
                  <td>{equipment.temperature}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
export default DataTable;
