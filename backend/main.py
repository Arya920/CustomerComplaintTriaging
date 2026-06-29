import uuid
from datetime import datetime
from fastapi import FastAPI, Query
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional

from backend.models import ComplaintIngest, ComplaintRecord
from backend.classifier import classify_and_route
from backend.database import init_db, save_complaint, get_all_complaints

app = FastAPI(title="Customer Complaint Routing Engine API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

@app.post("/api/complaints", response_model=ComplaintRecord)
async def ingest_complaint(complaint: ComplaintIngest):
    # 1. Classify and determine routing/SLA
    analysis = classify_and_route(complaint.text)
    
    # 2. Create full record
    record_dict = {
        "id": str(uuid.uuid4()),
        "customer_name": complaint.customer_name,
        "text": complaint.text,
        "created_at": datetime.utcnow().isoformat() + "Z",
        **analysis
    }
    
    # 3. Save to database
    save_complaint(record_dict)
    
    return ComplaintRecord(**record_dict)

@app.get("/api/complaints", response_model=List[ComplaintRecord])
def get_complaints(team: Optional[str] = Query(None, description="Filter by team routed to")):
    return get_all_complaints(team=team)

# Mount frontend static files
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
