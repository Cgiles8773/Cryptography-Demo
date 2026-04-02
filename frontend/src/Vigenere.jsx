import { useState } from 'react'
import Navbar from './assets/navbar'

export default function Vigenere()
{
    const [results, setResults] = useState([])
    const [enciphered, setEnciphered] = useState('')

    return (
        <>
            <Navbar/>
            <h1>Vigenère Cipher Demo</h1>
            <h3>What is a Vigenere Cipher: The Vigenere cipher uses a keyword, to shift letters in the plaintext n letters forward
                in the alphabet, where n is the position of the keywords letter in the alphabet. Think of taking each letter and adding the
                keyword to it, like 'secret message' + 'abc' = 'sferfv mfusbie'. This cipher was much more difficult to break by hand,
                but has since been triviliazed by computers.
            </h3>
            <a href="https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher">Learn more</a>
            <div className="cipher-grid">
                <div className="cipher-cell">
                    <h2>Decipher</h2>
                    <VigenereDecipherForm onResults={setResults}/>
                </div>
                <div className="cipher-cell output">
                    <h2>Decipher Results</h2>
                    <ol>
                        {results.map((candidate, i) => (
                            <li key={i}>
                                {candidate.text} (key: <strong>{candidate.key}</strong>, score: {candidate.score.toFixed(2)})
                            </li>
                        ))}
                    </ol>
                </div>
                <div className="cipher-cell">
                    <h2>Encipher</h2>
                    <VigenereEncipherForm onResult={setEnciphered}/>
                </div>
                <div className="cipher-cell output">
                    <h2>Encipher Result</h2>
                    <p>{enciphered}</p>
                </div>
            </div>
        </>
    )
}

function VigenereEncipherForm({ onResult })
{
    const [input, setInput] = useState('')
    const [key, setKey] = useState('')

    function handleSubmit(e) {
        e.preventDefault()
        fetch(`/api/vigenere/encipher?input=${encodeURIComponent(input)}&key=${encodeURIComponent(key)}`)
            .then(r => r.json())
            .then(data => onResult(data))
    }

    return (
        <form onSubmit={handleSubmit}>
            <textarea value={input} onChange={e => setInput(e.target.value)} placeholder="Plaintext"/>
            <input type="text" value={key} onChange={e => setKey(e.target.value)} placeholder="Key"/>
            <button type="submit">Encipher</button>
        </form>
    )
}

function VigenereDecipherForm({ onResults })
{
    const [input, setInput] = useState('')

    function handleSubmit(e) {
        e.preventDefault()
        fetch(`/api/vigenere/decipher?input=${encodeURIComponent(input)}`)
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
