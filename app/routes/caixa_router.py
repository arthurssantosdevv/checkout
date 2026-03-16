import sqlite3
from fastapi import APIRouter, HTTPException, status
from app.schemas.caixa_schema import CaixaBase
from app.connection import get_connection
from zoneinfo import ZoneInfo
from datetime import datetime

caixa_router = APIRouter(prefix="/caixa", tags=["caixa"])

@caixa_router.post("/criar-caixa")
def criar_caixa(caixa: CaixaBase):
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO caixas (nome, aberto_por, aberto_em)
            VALUES (?, ?, ?)
        """, (
            caixa.nome,
            caixa.aberto_por,
            agora
        ))
        
        conn.commit()
        return {"status": "sucesso", 
                "mensagem": "Caixa criado com sucesso"}
        
    except sqlite3.Error as e:
        conn.rollback()
        
        conn.commit()
        return {"status": "sucesso", 
                "mensagem": "Caixa criado com sucesso"}
        
    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Erro no banco de dados: {str(e)}")
    finally:
        conn.close()