import { useState, useEffect } from 'react'
import Navbar from './assets/navbar'

function App() {
  const [apiMessage, setApiMessage] = useState('')

  useEffect(() => {
    fetch('/api/hello')
      .then(r => r.json())
      .then(data => setApiMessage(data.message))
      .catch(() => setApiMessage('Backend not connected'))
  }, [])

  return (
    <>
      <Navbar/>
      <div>
        <h1>Cryptography Zone</h1>
        <h2>Developed by Collin Giles</h2>
      </div>
    </>
  )
}

export default App
