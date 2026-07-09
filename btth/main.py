from fastapi import FastAPI, Depends
from database import get_db
from service import create_shipment, get_shipments

app = FastAPI()

@app.post("/shipments")
def add_shipment(
    tracking_number: str,
    db = Depends(get_db)
):
    return create_shipment(tracking_number, db)


@app.get("/shipments")
def show_shipments(
    db = Depends(get_db)
):
    return get_shipments(db)