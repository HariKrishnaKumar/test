from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from models import schemas, reservation as reservation_model
from dependencies import get_db

router = APIRouter(
    prefix="/reservations",
    tags=["Reservations"]
)

@router.post("/", response_model=schemas.Reservation, status_code=status.HTTP_201_CREATED)
def create_reservation(reservation: schemas.ReservationCreate, db: Session = Depends(get_db)):
    """
    Create a new reservation.
    """
    db_reservation = reservation_model.Reservation(**reservation.dict())
    db.add(db_reservation)
    db.commit()
    db.refresh(db_reservation)
    return db_reservation

@router.get("/", response_model=List[schemas.Reservation])
def get_reservations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all reservations.
    """
    reservations = db.query(reservation_model.Reservation).offset(skip).limit(limit).all()
    return reservations

@router.get("/{reservation_id}", response_model=schemas.Reservation)
def get_reservation(reservation_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific reservation by ID.
    """
    db_reservation = db.query(reservation_model.Reservation).filter(reservation_model.Reservation.id == reservation_id).first()
    if db_reservation is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reservation not found")
    return db_reservation

@router.delete("/{reservation_id}", status_code=status.HTTP_204_NO_CONTENT)
def cancel_reservation(reservation_id: int, db: Session = Depends(get_db)):
    """
    Cancel a reservation by ID.
    """
    db_reservation = db.query(reservation_model.Reservation).filter(reservation_model.Reservation.id == reservation_id).first()
    if db_reservation is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reservation not found")
    db.delete(db_reservation)
    db.commit()
    return