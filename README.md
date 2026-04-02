# Cryptography App
**Developed by Collin Giles**
A web app demo of various cryptographic concepts

---

## Setup

### Backend

**PowerShell:**
```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**bash (macOS/Linux):**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

> If PowerShell blocks the activation script, run this once:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### Frontend

```bash
cd frontend
npm install
```

---

## Running

### Backend

**PowerShell:**
```powershell
cd backend
venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

**bash (macOS/Linux):**
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

Runs at `http://localhost:8000`. API docs available at `http://localhost:8000/docs`.

### Frontend

```bash
cd frontend
npm run dev
```

Runs at `http://localhost:5173`.

---

## Notes

- The frontend proxies `/api` requests to the backend (`http://localhost:8000`), so both services must be running for API calls to work.
- To add new backend routes, edit `backend/main.py` and prefix the path with `/api/`.
