from fastapi import FastAPI
from app.routes.produtos_routes import produto_router
from app.routes.cliente_router import cliente_router
from app.routes.funcionario_router import funcionario_router
from app.routes.vendas_routes import venda_router
from app.routes.caixa_router import caixa_router

app = FastAPI(
    title="Supermarket PDV API",
    description="API de sistema de checkout de supermercado",
    version="1.0.0")

@app.get("/")
def root():
    return {"message": "API do sistema PDV funcionando"}

app.include_router(produto_router)
app.include_router(cliente_router)
app.include_router(funcionario_router)
app.include_router(venda_router)
app.include_router(caixa_router)