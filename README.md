# AQSA-ML: Adaptive Query-Aware Semantic Data Anonymization

## Prerequisites
- Python 3.8+
- Node.js 16+

## Setup & Running

### Backend
1. Navigate to `backend` directory:
   ```bash
   cd backend
   ```
2. Install dependencies (if not already done):
   ```bash
   pip install -r requirements.txt
   ```
3. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```
   Server will run at `http://localhost:8000`. API Docs at `http://localhost:8000/docs`.

### Frontend
1. Navigate to `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies (if not already done):
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
   App will run at `http://localhost:5173`.
