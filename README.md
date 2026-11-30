# API de Oficina Mecânica

API para gerenciar clientes, veículos e serviços de uma oficina, feita com Django REST Framework.

## Requisitos

- Python
- PostgreSQL

## Como executar

1. Ative o ambiente virtual e instale as dependências:

   ```powershell
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Configure as variáveis do banco no arquivo `.env` na raiz do projeto:

   ```env
   DB_NAME=web
   DB_USER=postgres
   DB_PASSWORD=sua_senha
   DB_HOST=localhost
   DB_PORT=5432
   ```

3. Aplique as migrações e inicie o servidor:

   ```powershell
   python manage.py migrate
   python manage.py runserver
   ```

## Endpoints principais

Com o servidor em `http://127.0.0.1:8000`:

- Swagger: `/api/docs/`
- Token JWT: `POST /api/token/`
- Renovar token: `POST /api/token/refresh/`
- Versão da API: `/api/v1/`
- Clientes: `/api/v1/clientes/`
- Veículos: `/api/v1/veiculos/`
- Serviços: `/api/v1/servicos/`

As listagens aceitam busca com `?search=termo` e usam paginação de 10 itens.
