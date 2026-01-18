# Simple Cryptographic Hashing API

A simple FastAPI-based application to generate SHA-256 and MD5 hashes.

## Project Structure

```
project_root/
├── app/
│   ├── main.py         # FastAPI app
│   ├── routers/
│   │   └── hash_router.py
│   ├── services/
│   │   └── hashing_service.py
│   └── models/
│       └── hash_request.py
├── requirements.txt
└── README.md
```

## Quick Start Guide

Follow these steps to get the application running on your local machine.

### 1. Prerequisites
- **Python 3.8+** installed.
- Internet connection (to install dependencies).

### 2. Setup (Recommended: Virtual Environment)
Unzip the project, open a terminal in the project root, and run:

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Running the Application

You need to run the **Backend** and the **Frontend** in two separate terminals.

#### Terminal 1: Start FastAPI Backend
```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000
```
*The backend will be available at `http://127.0.0.1:8000`*

#### Terminal 2: Start Streamlit Frontend
```bash
streamlit run frontend/main.py
```
*The frontend will open automatically in your browser at `http://127.0.0.1:8501`*

## How to use
1. Open the Streamlit interface in your browser.
2. Enter the text you want to hash.
3. Select an algorithm (SHA-256 or MD5).
4. Click **Generate Hash**.
5. Observe the result! You can try changing a single letter to see how the hash changes completely.
