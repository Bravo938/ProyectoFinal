from fastapi import HTTPException
from app.services.rol_service import RolService
from app.schemas.rol_schema import RolCreate, RolResponse
from typing import List

class RolController:
    
    @staticmethod
    def get_all_roles():
        try:
            roles = RolService.get_all_roles()
            return {"data": roles, "count": len(roles)}
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al obtener roles: {str(e)}")
    
    @staticmethod
    def get_rol(rol_id: int):
        try:
            rol = RolService.get_rol_by_id(rol_id)
            if not rol:
                raise HTTPException(status_code=404, detail="Rol no encontrado")
            return {"data": rol}
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al obtener rol: {str(e)}")
    
    @staticmethod
    def create_rol(rol_data: RolCreate):
        try:
            # Convertir Pydantic model a dict
            rol_dict = rol_data.dict()
            nuevo_rol = RolService.create_rol(rol_dict)
            return {"message": "Rol creado exitosamente", "data": nuevo_rol}
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al crear rol: {str(e)}")
    
    @staticmethod
    def update_rol(rol_id: int, rol_data: RolCreate):
        try:
            rol_dict = rol_data.dict()
            rol_actualizado = RolService.update_rol(rol_id, rol_dict)
            return {"message": "Rol actualizado exitosamente", "data": rol_actualizado}
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al actualizar rol: {str(e)}")
    
    @staticmethod
    def delete_rol(rol_id: int):
        try:
            success = RolService.delete_rol(rol_id)
            if not success:
                raise HTTPException(status_code=404, detail="Rol no encontrado")
            return {"message": "Rol eliminado exitosamente"}
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error al eliminar rol: {str(e)}")