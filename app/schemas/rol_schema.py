from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class RolBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    permisos: Optional[Dict[Any, Any]] = None

class RolCreate(RolBase):
    pass

class RolResponse(RolBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True