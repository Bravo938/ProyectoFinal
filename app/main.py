from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import roles
# Crear aplicación FastAPI
app = FastAPI(
    title="Veterinaria API",
    description="Sistema de gestión para clínica veterinaria",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ruta de salud
@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de Veterinaria"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "API funcionando correctamente"}

# Ruta para probar conexión a BD
@app.get("/test-db")
def test_db():
    """Prueba simple de conexión a la base de datos existente"""
    from app.config.database import SessionLocal
    
    db = SessionLocal()
    try:
        # Ejecutar una consulta simple
        result = db.execute("SELECT 1 as conexion_ok")
        db.close()
        return {
            "status": "success", 
            "message": "✅ Conexión a la base de datos exitosa",
            "database": "Conectado a MySQL"
        }
    except Exception as e:
        return {"status": "error", "message": f"❌ Error de conexión: {str(e)}"}
    

# rutas de app
app.include_router(roles.router, prefix="/roles", tags=["Roles"])