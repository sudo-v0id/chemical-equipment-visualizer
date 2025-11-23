import { useState } from 'react'
import Login from './components/Login'
import UploadCsv from './components/UploadCsv'
import DataTable from './components/DataTable'
import UploadHistory from './components/UploadHistory'
import DataVisualization from './components/DataVisualization'
import { API_BASE_URL } from './config'
import './styles/App.css'

function App() {
  const [token, setToken] = useState(sessionStorage.getItem('token'))
  const [hasUploaded, setHasUploaded] = useState(false)

  const handleLogout = () => {
    sessionStorage.removeItem('token')
    setToken(null)
    setHasUploaded(false)
  }

  const handleDownloadReport = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/generate-report/`, {
        headers: {
          'Authorization': `Token ${sessionStorage.getItem('token')}`
        }
      })
      
      if (response.ok) {
        const blob = await response.blob()
        const url = window.URL.createObjectURL(blob)
        const link = document.createElement('a')
        link.href = url
        link.download = `equipment_report_${new Date().getTime()}.pdf`
        document.body.appendChild(link)
        link.click()
        window.URL.revokeObjectURL(url)
        document.body.removeChild(link)
      } else {
        alert('Failed to generate report')
      }
    } catch (error) {
      alert('Error downloading report: ' + error.message)
    }
  }

  if (!token) {
    return <Login onLoginSuccess={(newToken) => setToken(newToken)} />
  }
  
  return (
    <div className="app-container">
      <header className="app-header">
        <h1>Chemical Equipment Visualizer</h1>
        <div className="header-actions">
          {hasUploaded && (
            <button onClick={handleDownloadReport} className="download-btn">
              Download PDF Report
            </button>
          )}
          <button onClick={handleLogout} className="logout-btn">
            Logout
          </button>
        </div>
      </header>

      <main className="app-main">
        <UploadCsv onUploadSuccess={() => setHasUploaded(true)} />
        <DataVisualization />
        <DataTable />
        <UploadHistory />
      </main>
    </div>
  )
}

export default App
