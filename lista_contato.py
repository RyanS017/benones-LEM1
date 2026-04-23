import json

contatos = [
    {"nome": "Alice", "numero": "11963575112"},
    {"nome": "Bob", "numero": "119635544512"},
    {"nome": "Charlie", "numero": "119637485112"}
]


@app.get("/contatos")
def get_contatos() -> List[Dict]:
    return db.listar()

@app.post("/contatos")
def criar_contato(contato: Dict):
    db.adicionar(contato)
    return contato

@app.delete("/contatos/{nome}")
def deletar_contato(nome: string):
    removido = contatos.pop(nome)
    return {"removido": removido}

