import { useState } from 'react'
import UploadCsv from './components/UploadCsv'
import DataTable from './components/DataTable'
import UploadHistory from './components/UploadHistory'
import DataVisualization from './components/DataVisualization'
import './App.css'

function App() {
  
  return (
    <>
      <h1>Chemical Equipment Visualizer</h1>
      <UploadCsv />
      <DataVisualization />
      <DataTable />
      <UploadHistory />


    </>
  )
}

export default App
