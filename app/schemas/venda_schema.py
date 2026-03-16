from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class VendaCreate(BaseModel):
    cpf_cliente: str
    funcionario_id: int
    caixa_id: int
    produto: str
    quantidade: int
    total: float
    desconto: float

class VendaResponse(BaseModel):
    id: int
    data_venda: datetime
    class Config:
        from_attributes = True