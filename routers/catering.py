from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from models import schemas, catering as catering_model
from dependencies import get_db

router = APIRouter(
    prefix="/catering",
    tags=["Catering"]
)

@router.post("/requests", response_model=schemas.CateringRequest, status_code=status.HTTP_201_CREATED)
def submit_catering_request(request: schemas.CateringRequestCreate, db: Session = Depends(get_db)):
    """
    Submit a new catering request.
    """
    db_request = catering_model.CateringRequest(**request.dict())
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

@router.get("/requests", response_model=List[schemas.CateringRequest])
def get_all_catering_requests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all catering requests.
    """
    requests = db.query(catering_model.CateringRequest).offset(skip).limit(limit).all()
    return requests

@router.get("/requests/{request_id}", response_model=schemas.CateringRequest)
def get_catering_request(request_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific catering request by ID.
    """
    db_request = db.query(catering_model.CateringRequest).filter(catering_model.CateringRequest.id == request_id).first()
    if db_request is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Catering request not found")
    return db_request

@router.put("/requests/{request_id}", response_model=schemas.CateringRequest)
def update_catering_request_status(request_id: int, status_update: schemas.CateringRequestUpdate, db: Session = Depends(get_db)):
    """
    Update the status of a catering request (e.g., 'Confirmed', 'Completed').
    """
    db_request = db.query(catering_model.CateringRequest).filter(catering_model.CateringRequest.id == request_id).first()
    if db_request is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Catering request not found")

    db_request.status = status_update.status
    db.commit()
    db.refresh(db_request)
    return db_request