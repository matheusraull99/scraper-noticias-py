import requests
from bs4 import BeautifulSoup
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Noticia:
    titulo: str
    link: str
    fonte: str
    coletado_em: str = field(default_factory=lambda: datetime.now().isoformat())

def scrape_hn(limite=10) -> list[Noticia]:
    url = "https://news.ycombinator.com"
    r = requests.get(url, timeout=10, headers={"User-Agent":"Mozilla/5.0"})
    soup = BeautifulSoup(r.text, "lxml")
    noticias = []
    for row in soup.select(".athing")[:limite]:
        a = row.select_one(".titleline a")
        if a:
            noticias.append(Noticia(titulo=a.text.strip(), link=a["href"], fonte="Hacker News"))
    return noticias
