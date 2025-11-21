import { useState } from 'react'
import UploadCsv from './components/UploadCsv'
import DataTable from './components/DataTable'
import './App.css'

function App() {
  
  return (
    <>
      <h1>Chemical Equipment Visualizer</h1>
      <UploadCsv />
      <DataTable />

    </>
  )
}

export default App
