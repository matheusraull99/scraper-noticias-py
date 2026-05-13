import json
from pathlib import Path

FILE = Path("noticias.json")

def salvar(noticias):
    existentes = carregar()
    links = {n["link"] for n in existentes}
    novas = [vars(n) for n in noticias if n.link not in links]
    existentes.extend(novas)
    FILE.write_text(json.dumps(existentes, ensure_ascii=False, indent=2), encoding="utf-8")
    return len(novas)

def carregar():
    if not FILE.exists(): return []
    return json.loads(FILE.read_text(encoding="utf-8"))
