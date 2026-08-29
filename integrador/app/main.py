from fastapi import FastAPI

from app.modulos.producto.routers import router as producto_router
from app.modulos.categoria.routers import router as categoria_router


def create_app() -> FastAPI:
    app = FastAPI(title="Ejercicio Integrador - Stock de Productos")

    app.include_router(producto_router)
    app.include_router(categoria_router)

    return app


app = create_app()