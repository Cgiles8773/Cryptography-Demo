import { Link } from 'react-router-dom'

export default function Navbar()
{
    return (
        <nav>
            <Link to="/">Home</Link>
            <Link to="/caesar">Caesar Cipher</Link>
            <Link to="/vigenere">Vigenere Cipher</Link>
        </nav>
    )
}