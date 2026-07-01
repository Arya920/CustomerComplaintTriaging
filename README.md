# Enterprise Customer Complaint Routing Engine

An intelligent complaint management and routing system built as a Hackathon MVP. This application automatically ingests customer complaints, classifies them by category and priority using a keyword-based rules engine, assigns SLA deadlines, and routes them to the appropriate department. It also features a responsive enterprise dashboard for teams to monitor and resolve their specific queues.

## 🚀 Features

- **Automated Triage & Routing**: Automatically categorizes incoming text into Billing, Technical Support, Delivery, or General inquiries.
- **Priority & SLA Management**: Detects sentiment and urgency keywords to assign Critical, High, Medium, or Low priority, establishing SLA deadlines (1 hour to 48 hours).
- **RESTful API**: Fast and robust API built with FastAPI for complaint ingestion and data retrieval.
- **Enterprise Dashboard**: A sleek, vanilla HTML/CSS/JS frontend dashboard to view high-level KPIs and drill down into specific departmental queues using a master-detail view.
- **Traffic Simulator**: Includes a Python script to simulate real-time customer traffic, perfect for testing and demonstrations.

## 🛠️ Technology Stack

- **Backend**: Python, [FastAPI](https://fastapi.tiangolo.com/), Uvicorn, SQLite
- **Frontend**: Vanilla HTML5, CSS3, JavaScript
- **Testing/Simulation**: `requests` library

## 📁 Project Structure

```text
CustomerComplaintplatform/
├── backend/
│   ├── classifier.py        # Rule-based classification & routing logic
│   ├── database.py          # SQLite database initialization & CRUD operations
│   ├── main.py              # FastAPI application & API routes
│   └── models.py            # Pydantic data models (schema)
├── frontend/
│   ├── index.html           # Enterprise dashboard UI
│   ├── styles.css           # UI styling
│   └── app.js               # Frontend logic and API integration
├── scripts/
│   └── simulate_traffic.py  # Script to generate mock complaint traffic
├── complaints.db            # SQLite database file (auto-generated)
└── requirements.txt         # Python dependencies
```

## ⚙️ Setup and Installation

1. **Navigate to the project directory**:
   ```bash
   cd CustomerComplaintplatform
   ```

2. **Create a Virtual Environment** (Recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃‍♂️ Running the Application

### 1. Start the API Server
Run the FastAPI backend using Uvicorn. From the root directory, execute:
```bash
uvicorn backend.main:app --reload --port 8080
```
*Note: The frontend static files are automatically mounted and served by the FastAPI application at the root path (`/`).*

### 2. View the Dashboard
Once the server is running, open your web browser and navigate to:
[http://127.0.0.1:8080/](http://127.0.0.1:8080/)

### 3. Simulate Live Traffic
To see the dashboard populate in real-time with realistic data, open a new terminal window, activate your virtual environment, and run the traffic simulator:
```bash
python scripts/simulate_traffic.py
```
This script will continuously send randomized mock complaints to the API until you stop it by pressing `Ctrl+C`.

## 🧠 How the Classifier Works

Currently implemented as a rule-based engine for the MVP. In a production setting, this is architected to be easily swapped for an ML model (e.g., HuggingFace Transformers).
- **Categories**: Scans for keywords (e.g., "charge", "refund" -> *Billing*; "crash", "bug" -> *Technical Support*).
- **Priorities**: Scans for urgency indicators (e.g., "lawsuit", "scam" -> *Critical*; "angry", "broken" -> *High*).
- **Routing**: Automatically maps the assigned category to a specific internal team (e.g., *Billing* -> *Finance Team*).

## 📄 API Endpoints

- `POST /api/complaints`: Ingest a new complaint. Expects a JSON payload with `customer_name` and `text`.
- `GET /api/complaints`: Retrieve a list of complaints. Accepts an optional `team` query parameter to filter by department.
