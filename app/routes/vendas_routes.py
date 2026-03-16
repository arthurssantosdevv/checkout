import sqlite3
import bcrypt
from fastapi import APIRouter, HTTPException, status
from app.schemas.venda_schema import VendaCreate
from app.connection import get_connection
from zoneinfo import ZoneInfo
from datetime import datetime

venda_router = APIRouter(prefix="/venda", tags=["venda"])

@venda_router.post("/registrar-venda")
def registrar_venda(venda: VendaCreate):
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT id FROM clientes WHERE cpf = ?", (venda.cpf_cliente,))
        resultado = cursor.fetchone()
        
        if not resultado:
            raise HTTPException(
                status_code=404, 
                detail="Cliente não encontrado com este CPF. Cadastre o cliente primeiro."
            )
        
        cliente_id = resultado[0]

        cursor.execute("""
            INSERT INTO vendas (
                cliente_id, funcionario_id, caixa_id, produto, 
                quantidade, total, desconto, data_venda
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            cliente_id,
            venda.funcionario_id,
            venda.caixa_id,
            venda.produto,
            venda.quantidade,
            venda.total,
            venda.desconto,
            agora.isoformat()
        ))
        
        conn.commit()
        return {
            "status": "sucesso", 
            "venda_id": cursor.lastrowid,
            "mensagem": "Venda registrada com sucesso!"
        }

    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao registrar venda: {str(e)}")
    finally:
        conn.close()