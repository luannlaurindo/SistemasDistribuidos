import os
from fastapi import FastAPI, HTTPException
import httpx
from tenacity import retry, stop_after_attempt, wait_fixed
from circuitbreaker import circuit

app = FastAPI(title="API Gateway Resiliente")


NEGOCIO_URL = os.getenv("NEGOCIO_URL", "http://localhost:8001")


def fallback_dados():
    return {
        "status": "degradado",
        "mensagem": "Serviço de negócio instável. Retornando dados em cache.",
        "dados": [{"aviso": "Os dados reais não puderam ser carregados agora."}]
    }


@retry(stop=stop_after_attempt(3), wait=wait_fixed(1))
@circuit(failure_threshold=3, recovery_timeout=15, fallback_function=fallback_dados)
async def buscar_dados_com_resiliencia():
    # Timeout de 2 segundos para evitar estrangulamento da rede
    async with httpx.AsyncClient(timeout=2.0) as client:
        response = await client.get(f"{NEGOCIO_URL}/dados")
        response.raise_for_status()
        return response.json()


@app.get("/consultar-dados")
async def consultar_dados():
    try:
        return await buscar_dados_com_resiliencia()
    except Exception as e:
        raise HTTPException(status_code=503, detail="Sistemas indisponíveis no momento.")


@app.get("/resumo-uf")
async def consultar_resumo_uf():
    try:
        async with httpx.AsyncClient(timeout=2.0) as client:
            response = await client.get(f"{NEGOCIO_URL}/casos-por-uf")
            response.raise_for_status()
            return response.json()
    except Exception as e:
        raise HTTPException(status_code=503, detail="Sistemas indisponíveis no momento.")