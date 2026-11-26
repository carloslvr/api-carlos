# API Clínica Pet

Uma segunda versão da API de tutores e pets, mantendo as mesmas operações principais do projeto de referência, com organização e nomes de rotas diferentes.

## Banco de dados

Crie o banco e as tabelas no MySQL:

```sql
CREATE DATABASE clinica_pet;
USE clinica_pet;

CREATE TABLE tutores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20)
);

CREATE TABLE pets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    especie VARCHAR(50) NOT NULL,
    tutorId INT NOT NULL,
    FOREIGN KEY (tutorId) REFERENCES tutores(id)
);
```

## Como executar

1. Instale as dependências com `pip install -r requirements.txt`.
2. Copie `.env.example` para `.env`.
3. Preencha as credenciais do MySQL no arquivo `.env`.
4. Crie o banco e as tabelas com o SQL acima.
5. Execute `uvicorn main:app --reload`.
6. Abra `http://127.0.0.1:8000/docs` para testar as rotas.

## Rotas disponíveis

- `GET /tutores` — lista todos os tutores.
- `GET /tutores/{id}` — consulta um tutor pelo ID.
- `GET /pets` — lista todos os pets.
- `GET /pets/{id}` — consulta um pet pelo ID.

As consultas por ID retornam HTTP 404 quando o registro não existe.
