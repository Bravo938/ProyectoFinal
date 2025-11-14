from app.config.database import SessionLocal
from typing import List, Optional

class RolService:
    
    @staticmethod
    def get_all_roles():
        """Obtener todos los roles usando SQL directo"""
        db = SessionLocal()
        try:
            result = db.execute("SELECT * FROM roles")
            roles = result.mappings().all()  # Convierte a diccionarios
            return roles
        except Exception as e:
            raise e
        finally:
            db.close()
    
    @staticmethod
    def get_rol_by_id(rol_id: int):
        """Obtener un rol por ID"""
        db = SessionLocal()
        try:
            result = db.execute("SELECT * FROM roles WHERE id = :id", {"id": rol_id})
            rol = result.mappings().first()
            return rol
        except Exception as e:
            raise e
        finally:
            db.close()
    
    @staticmethod
    def create_rol(rol_data: dict):
        """Crear un nuevo rol"""
        db = SessionLocal()
        try:
            query = """
                INSERT INTO roles (nombre, descripcion, permisos) 
                VALUES (:nombre, :descripcion, :permisos)
            """
            result = db.execute(query, rol_data)
            db.commit()
            
            # Obtener el rol recién creado
            new_id = result.lastrowid
            return RolService.get_rol_by_id(new_id)
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
    
    @staticmethod
    def update_rol(rol_id: int, rol_data: dict):
        """Actualizar un rol"""
        db = SessionLocal()
        try:
            # Construir query dinámicamente
            set_clause = ", ".join([f"{key} = :{key}" for key in rol_data.keys()])
            query = f"UPDATE roles SET {set_clause} WHERE id = :id"
            
            rol_data["id"] = rol_id
            db.execute(query, rol_data)
            db.commit()
            
            return RolService.get_rol_by_id(rol_id)
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
    
    @staticmethod
    def delete_rol(rol_id: int):
        """Eliminar un rol"""
        db = SessionLocal()
        try:
            # Verificar si existe primero
            rol = RolService.get_rol_by_id(rol_id)
            if not rol:
                return False
            
            db.execute("DELETE FROM roles WHERE id = :id", {"id": rol_id})
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()