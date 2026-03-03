# hello-agentic-test

> Test repo created by **Agentic Gateway** — a simple [FastAPI](https://fastapi.tiangolo.com/) application with three endpoints.

---

## 📋 Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Health check — confirms the service is running |
| `GET` | `/greet/{name}` | Returns a personalised greeting for `name` |
| `POST` | `/echo` | Echoes back the JSON body sent by the client |

---

## 🚀 Setup & Running Locally

### Prerequisites

- Python **3.10+**
- `pip` or any virtual-environment manager (e.g. `venv`, `conda`)

### 1. Clone the repository

```bash
git clone https://github.com/aniketk13/hello-agentic-test.git
cd hello-agentic-test
```

### 2. Create & activate a virtual environment

```bash
# Create
python -m venv .venv

# Activate — macOS / Linux
source .venv/bin/activate

# Activate — Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the development server

```bash
uvicorn main:app --reload
# or simply:
python main.py
```

The API will be available at **http://127.0.0.1:8000**.

---

## 🧪 Quick Test

```bash
# Health check
curl http://127.0.0.1:8000/

# Greeting
curl http://127.0.0.1:8000/greet/Alice

# Echo
curl -X POST http://127.0.0.1:8000/echo \
     -H 'Content-Type: application/json' \
     -d '{"payload": {"hello": "world"}}'
```

---

## 📖 Interactive Docs

FastAPI ships with built-in interactive documentation:

- **Swagger UI** → http://127.0.0.1:8000/docs
- **ReDoc** → http://127.0.0.1:8000/redoc

---

## 🗂 Project Structure

```
hello-agentic-test/
├── main.py           # FastAPI application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## 📄 License

MIT
