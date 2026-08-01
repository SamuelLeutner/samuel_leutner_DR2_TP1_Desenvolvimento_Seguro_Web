# Estrutura do Projeto eventos-api

Este projeto foi reorganizado em módulos distintos para facilitar a manutenção, reduzir conflitos de código e agilizar o onboarding de novos desenvolvedores:

* **`routers/`**: Contém a camada de roteamento REST. Responsável por expor os endpoints (APIRouters), receber requisições HTTP e delegar o processamento.
* **`models.py`**: Centraliza os schemas Pydantic. É a fronteira de tipagem que valida os dados de entrada (Request) e controla a exposição dos dados de saída (Response).
* **`database.py`**: Isola a camada de acesso a dados. Atualmente simula um banco em memória, mantendo a lógica de persistência separada das rotas e regras de negócio.