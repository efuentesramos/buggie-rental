# app/entrypoints/api/routes/buggie.py

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from app.entrypoints.api.schemas.buggie_dto import BuggieIn, BuggieOut
from app.infrastructure.db.repositories.buggie_impl import BuggieRepositoryImpl
# from domain.entities.buggie import Buggie
# from application.use_cases.buggie_use_cases import create_buggie_uc, list_buggies_uc
from app.application.services.buggie_services import BuggieService
from app.infrastructure.db.session import SessionLocal

router = APIRouter(prefix="/buggies", tags=["Buggies"])


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_buggie_service(db: Session = Depends(get_db)) -> BuggieService:
    return BuggieService(BuggieRepositoryImpl(db))


# @router.post("/", response_model=BuggieOut)
# def create_buggie(data: BuggieIn):
#     repo = BuggieRepositoryImpl()
#     buggie_entity = Buggie(code=data.code, description=data.description)
#     created = BuggieService.create_buggie(repo, buggie_entity)
#     return created


@router.post("/", response_model=BuggieOut)
def create_buggie(buggie_data: BuggieIn, service: BuggieService = Depends(get_buggie_service)):
    buggie = service.create_buggie(buggie_data.code, buggie_data.description)
    return BuggieOut.from_entity(buggie)


# @router.get("/", response_model=List[BuggieOut])
# def list_buggies():
#     repo = BuggieRepositoryImpl()
#     return BuggieService.get_all_buggies(repo)


@router.get("/", response_model=List[BuggieOut])
def list_buggies(service: BuggieService = Depends(get_buggie_service)): 
    buggies = service.get_all_buggies()
    return [BuggieOut.from_entity(buggie) for buggie in buggies]
#    return service.get_all_buggies()
