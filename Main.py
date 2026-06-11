from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from supabase import create_client, Client
import uuid

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

url: str = "https://vdpdzfenffkkjjjrpihi.supabase.co"
key: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZkcGR6ZmVuZmZra2pqanJwaWhpIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODExNjE1MTUsImV4cCI6MjA5NjczNzUxNX0.K8vnSCBe5MWMxlztJ5H6KS3mE_QtqVI0BUr0kXm-PM0"
supabase: Client = create_client(url, key)

class TicketRequest(BaseModel):
    routeId: str
    date: str
    seat: str

@app.post("/book-ticket")
def book_ticket(request: TicketRequest):
    try:
        ticket_id = str(uuid.uuid4())
        data = supabase.table("Tickets").insert({
            "id": ticket_id,
            "route_name": request.routeId,
            "seat_number": request.seat
        }).execute()
        return {"status": "success", "ticket_id": ticket_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Could not save to database")

@app.get("/get-tickets")
def get_tickets():
    try:
        response = supabase.table("Tickets").select("*").execute()
        return {"status": "success", "tickets": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Could not fetch tickets")