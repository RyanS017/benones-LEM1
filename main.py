from fastapi import FastAPI
from typing import List, Dict
import lista_contato
import listar_contato

app = FastAPI()

@app.get("/contatos")
def get_contatos() -> List[Dict]:
    return lista_contato.listar()


@app.post("/contatos")
def criar_contato(contato: Dict):
    db.adicionar(contato)
    return contato