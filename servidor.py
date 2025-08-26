from lchain2 import chain # <--- importando da chain no codigo da IA
from fastapi import FastAPI # <--- Biblioteca que trabalha com APIs no Python
from langserve import add_routes # <--- cria um rota para a url do servidor local

app = FastAPI(title="Meu app de IA", description="Traduza o texto que você ") # <--- criar o app

add_routes(app, chain, path="/tradutor") # <--- add a rota


if __name__ == "__main__": # <--- condiciona o app a abrir um servidor local com a biblioteca uvicorn
    import uvicorn

    uvicorn.run(app, host="localhost", port=8000) # <--- nome do host para acesso e porta livre no windows