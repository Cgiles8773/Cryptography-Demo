import { useState } from 'react'
import Navbar from './assets/navbar'


export default function Caesar()
{
    const [results, setResults] = useState([])
    const [enciphered, setEnciphered] = useState('')

    return (
        <>
            <Navbar/>
            <h1>Caesar Cipher Demo</h1>
            <h3>What is a Caesar Cipher: The Caesar cipher is a very basic cipher that replaces each nth letter of the message with
             the nth+kth letter of the alphabet, where k is the amount to shift by. Simply put, you move your letters down the alphabet, 
             wrapping around once they pass z. This cipher is pretty easy to compute, but also easy to break - even without computers.</h3>
            <a href="https://en.wikipedia.org/wiki/Caesar_cipher">Learn more</a>
            <div className="cipher-grid">
                <div className="cipher-cell">
                    <h2>Decipher</h2>
                    <CaesarForm onResults={setResults}/>
                </div>
                <div className="cipher-cell output">
                    <h2>Decipher Results</h2>
                    <ol>
                        {results.map((candidate, i) => (
                            <li key={i}>{candidate.text} (score: {candidate.score.toFixed(2)})</li>
                        ))}
                    </ol>
                </div>
                <div className="cipher-cell">
                    <h2>Encipher</h2>
                    <CaesarEncipherForm onResult={setEnciphered}/>
                </div>
                <div className="cipher-cell output">
                    <h2>Encipher Result</h2>
                    <p>{enciphered}</p>
                </div>
            </div>
        </>
    )
}

function CaesarEncipherForm({ onResult })
{
    const [input, setInput] = useState('')
    const [shift, setShift] = useState(1)

    function handleSubmit(e) {
        e.preventDefault()
        fetch(`/api/caesar/encipher?input=${encodeURIComponent(input)}&shift=${shift}`)
            .then(r => r.json())
            .then(data => onResult(data))
    }

    return (
        <form onSubmit={handleSubmit}>
            <textarea value={input} onChange={e => setInput(e.target.value)} placeholder="Plaintext"/>
            <input type="number" value={shift} min={1} max={25} onChange={e => setShift(e.target.value)}/>
            <button type="submit">Encipher</button>
        </form>
    )
}

function CaesarForm({ onResults })
{
    const [input, setInput] = useState('')

    function handleSubmit(e) {
        e.preventDefault()
        fetch(`/api/caesar/decipher?input=${encodeURIComponent(input)}`)
            .then(r => r.json())
            .then(data => onResults(data))
    }

    return (
        <form onSubmit={handleSubmit}>
            <textarea value={input} onChange={e => setInput(e.target.value)} placeholder="Ciphertext"/>
            <button type="submit">Decipher</button>
        </form>
    )
}