from fastapi import APIRouter, Depends
from app.controllers.rol_controller import RolController
from app.schemas.rol_schema import RolCreate, RolResponse
from typing import List, Dict, Any

router = APIRouter(prefix="/roles", tags=["roles"])

@router.get("/", response_model=Dict[str, Any])
def get_roles():
    return RolController.get_all_roles()

@router.get("/{rol_id}", response_model=Dict[str, Any])
def get_rol(rol_id: int):
    return RolController.get_rol(rol_id)

@router.post("/", response_model=Dict[str, Any])
def create_rol(rol: RolCreate):
    return RolController.create_rol(rol)

@router.put("/{rol_id}", response_model=Dict[str, Any])
def update_rol(rol_id: int, rol: RolCreate):
    return RolController.update_rol(rol_id, rol)

@router.delete("/{rol_id}")
def delete_rol(rol_id: int):
    return RolController.delete_rol(rol_id)