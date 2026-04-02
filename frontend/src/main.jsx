import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import './index.css'
import App from './App.jsx'
import Caesar from './Caesar.jsx'
import Vigenere from './Vigenere.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<App />} />
        <Route path="/caesar" element={<Caesar />} />
        <Route path="/vigenere" element={<Vigenere />} />
      </Routes>
    </BrowserRouter>
  </StrictMode>,
)
