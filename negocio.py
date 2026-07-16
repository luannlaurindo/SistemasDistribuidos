import os
import psycopg2
from psycopg2.extras import RealDictCursor
from fastapi import FastAPI, HTTPException

app = FastAPI(title="API Negocio - Analise Dengue")


DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "dwtcc")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")

def conectar_banco():
    try:
        return psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
    except Exception as e:
        print(f"Erro na conexão com o banco: {e}")
        raise HTTPException(status_code=500, detail="Banco de dados inacessível.")

#Data
@app.get("/dados")
async def consultar_dados_completos():
    conn = conectar_banco()
    
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    query = """
        SELECT 
            data_notificacao, 
            ano, 
            uf_notificacao_sigla, 
            desc_classificacao, 
            idade_anos, 
            sexo 
        FROM dw.v_analise_dengue;
    """
    
    cur.execute(query)
    resultados = cur.fetchall()
    cur.close()
    conn.close()
    
    return resultados

#UF
@app.get("/casos-por-uf")
async def consultar_casos_uf():
    conn = conectar_banco()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    query = """
        SELECT 
            uf_notificacao_sigla, 
            COUNT(*) as quantidade_casos
        FROM dw.v_analise_dengue 
        GROUP BY uf_notificacao_sigla
        ORDER BY quantidade_casos DESC;
    """
    
    cur.execute(query)
    resultados = cur.fetchall()
    cur.close()
    conn.close()
    
    return resultados