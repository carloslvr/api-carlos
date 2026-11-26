import logging

from fastapi import FastAPI, HTTPException, Path, Request
from fastapi.responses import JSONResponse
from mysql.connector import Error as MySQLError

from database import executar_sql

app = FastAPI(title="API Clínica Pet")


@app.exception_handler(MySQLError)
def tratar_erro_banco(request: Request, exc: MySQLError):
    logging.getLogger("uvicorn.error").error("Erro de banco de dados: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Não foi possível acessar o banco de dados."},
    )


def formatar_tutor(tutor):
    return {
        "id": tutor["id"],
        "nome": tutor["nome"],
        "telefone": tutor["telefone"]
    }


@app.get("/tutores")
def obter_tutores():
    sql = "SELECT * FROM tutores"
    tutores = executar_sql(sql)

    return {
        "dados": [formatar_tutor(tutor) for tutor in tutores],
        "instrucaosql": {
            "sql": sql,
            "parametros": []
        }
    }


@app.get("/tutores/{id}")
def obter_tutor(id: int = Path(gt=0)):
    sql = "SELECT * FROM tutores WHERE id = %s"
    parametros = (id,)
    tutores = executar_sql(sql, parametros)

    if not tutores:
        raise HTTPException(status_code=404, detail="Tutor não encontrado.")

    return {
        "dados": formatar_tutor(tutores[0]),
        "instrucaosql": {
            "sql": sql,
            "parametros": list(parametros)
        }
    }


def formatar_pet(pet):
    return {
        "id": pet["id"],
        "nome": pet["nome"],
        "especie": pet["especie"],
        "tutorId": pet["tutorId"]
    }


@app.get("/pets")
def obter_pets():
    sql = "SELECT * FROM pets"
    pets = executar_sql(sql)

    return {
        "dados": [formatar_pet(pet) for pet in pets],
        "instrucaosql": {
            "sql": sql,
            "parametros": []
        }
    }


@app.get("/pets/{id}")
def obter_pet(id: int = Path(gt=0)):
    sql = "SELECT * FROM pets WHERE id = %s"
    parametros = (id,)
    pets = executar_sql(sql, parametros)

    if not pets:
        raise HTTPException(status_code=404, detail="Pet não encontrado.")

    return {
        "dados": formatar_pet(pets[0]),
        "instrucaosql": {
            "sql": sql,
            "parametros": list(parametros)
        }
    }
