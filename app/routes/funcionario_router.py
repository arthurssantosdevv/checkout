import sqlite3
import bcrypt
from fastapi import APIRouter, HTTPException, status
from app.schemas.funcionario_schema import FuncionarioBase
from app.connection import get_connection
from zoneinfo import ZoneInfo
from datetime import datetime

funcionario_router = APIRouter(prefix="/funcionario", tags=["funcionario"])

@funcionario_router.post("/criar-funcionario")
def criar_funcionario(funcionario: FuncionarioBase):
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        password_bytes = funcionario.senha.encode('utf-8')
        salt = bcrypt.gensalt(8)
        hashed_password = bcrypt.hashpw(password_bytes, salt)
        
        cursor.execute("""
            INSERT INTO funcionarios (nome, cargo, email, senha, criado_em)
            VALUES (?, ?, ?, ?, ?)
        """, (
            funcionario.nome,
            funcionario.cargo,
            funcionario.email,
            hashed_password.decode('utf-8'),
            agora.isoformat()
        ))
        
        conn.commit()
        return {"status": "sucesso", 
                "mensagem": "Funcionário criado com sucesso"}
        
    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Erro no banco de dados: {str(e)}")
    finally:
        conn.close()
        
@funcionario_router.put("/atualizar-funcionario/{id}")
def atualizar_funcionario(id: int, funcionario: FuncionarioBase):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT id FROM funcionarios WHERE id = ?", (id,))
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Funcionário não encontrado")

        password_bytes = funcionario.senha.encode("utf-8")
        salt = bcrypt.gensalt(8)
        hashed_password = bcrypt.hashpw(password_bytes, salt)
        senha_final = hashed_password.decode("utf-8")

        cursor.execute("""
            UPDATE funcionarios
            SET nome = ?, cargo = ?, email = ?, senha = ?
            WHERE id = ?
        """, (
            funcionario.nome,
            funcionario.cargo,
            funcionario.email,
            senha_final,
            id
        ))

        conn.commit()

        return {
            "status": "sucesso",
            "mensagem": "Funcionário atualizado com sucesso"
        }

    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Erro no banco de dados: {str(e)}")

    finally:
        conn.close()