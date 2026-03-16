import sqlite3
import bcrypt
from fastapi import APIRouter, HTTPException, status
from app.schemas.cliente_schema import ClienteBase, LoginSchema
from app.connection import get_connection
from zoneinfo import ZoneInfo
from datetime import datetime

cliente_router = APIRouter(prefix="/cliente", tags=["cliente"])

@cliente_router.post("/criar-cliente")
def criar_cliente(cliente: ClienteBase):
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        password_bytes = cliente.senha.encode('utf-8')
        salt = bcrypt.gensalt(8)
        hashed_password = bcrypt.hashpw(password_bytes, salt)
        
        cursor.execute("""
            INSERT INTO clientes (nome, cpf, telefone, email, senha, criado_em)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            cliente.nome,
            cliente.cpf,
            cliente.telefone,
            cliente.email,
            hashed_password.decode('utf-8'),
            agora.isoformat()
        ))
        
        conn.commit()
        return {"status": "sucesso", 
                "mensagem": "Cliente criado com sucesso"}
        
    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Erro no banco de dados: {str(e)}")
    finally:
        conn.close()
        
@cliente_router.post("/cliente-login")
def cliente_login(cliente: LoginSchema):
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT senha, nome FROM clientes WHERE email = ?", (cliente.email,))
        usuario = cursor.fetchone()
        
        if not usuario:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, 
                detail="E-mail ou senha incorretos"
            )
            
        senha_hash_db = usuario[0]
        nome_usuario = usuario[1]
        senha_correta = bcrypt.checkpw(
            cliente.senha.encode('utf-8'), 
            senha_hash_db.encode('utf-8')
        )
        
        if not senha_correta:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, 
                detail="E-mail ou senha incorretos"
            )
        return {
            "status": "sucesso",
            "mensagem": f"Bem-vindo, {nome_usuario}!",
        }
    finally:
        conn.close()
        
@cliente_router.put("/atualizar-cliente/{id}")
def atualizar_cliente(id: int, cliente: ClienteBase):
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT id FROM clientes WHERE id = ?", (id,))
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Cliente não encontrado")
        
        password_bytes = cliente.senha.encode('utf-8')
        salt = bcrypt.gensalt(8)
        hashed_password = bcrypt.hashpw(password_bytes, salt)
        senha_final = hashed_password.decode('utf-8')

        cursor.execute("""
            UPDATE clientes
            SET nome = ?, cpf = ?, telefone = ?, email = ?, senha = ?
            WHERE id = ?
        """, (
            cliente.nome,
            cliente.cpf,
            cliente.telefone,
            cliente.email,
            senha_final,
            id
        ))
        
        conn.commit()
        return {"status": "sucesso", "mensagem": "Cliente atualizado com sucesso"}
        
    except sqlite3.Error as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Erro no banco de dados: {str(e)}")
    finally:
        conn.close()