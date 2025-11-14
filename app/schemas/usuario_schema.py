from pydantic import BaseModel, EmailStr
from datetime import datetime, date
from typing import Optional

class UsuarioBase(BaseModel):
    email: EmailStr
    nombre: str
    apellido: str
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    especialidad: Optional[str] = None
    matricula: Optional[str] = None

class UsuarioCreate(UsuarioBase):
    password: str
    rol_id: int

class UsuarioUpdate(UsuarioBase):
    password: Optional[str] = None
    rol_id: Optional[int] = None

class UsuarioResponse(UsuarioBase):
    id: int
    rol_id: int
    activo: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True