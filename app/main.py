from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1 import departments, laboratories, auth

# Créer l'application FastAPI
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API pour la gestion des laboratoires techniques de l'INSTI",
    version="1.0.0",
    docs_url="/docs",  # Documentation Swagger
    redoc_url="/redoc"  # Documentation ReDoc
)

# Configuration CORS pour permettre les requêtes du frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],  # Permet toutes les méthodes (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Permet tous les headers
)

# Route de base pour vérifier que l'API fonctionne
@app.get("/")
async def root():
    return {
        "message": "Bienvenue sur l'API INSTI Labs",
        "version": "1.0.0",
        "docs": "/docs"
    }

# Route de santé (health check)
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "database": "connected"
    }

# Inclure les routers des différents modules
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["Authentification"])
app.include_router(departments.router, prefix=f"{settings.API_V1_STR}/departments", tags=["Départements"])
app.include_router(laboratories.router, prefix=f"{settings.API_V1_STR}/laboratories", tags=["Laboratoires"])

# Événement au démarrage
@app.on_event("startup")
async def startup_event():
    print(f"🚀 {settings.PROJECT_NAME} démarré avec succès!")
    print(f"📚 Documentation disponible sur: http://{settings.HOST}:{settings.PORT}/docs")

# Événement à l'arrêt
@app.on_event("shutdown")
async def shutdown_event():
    print("👋 Arrêt de l'API...")