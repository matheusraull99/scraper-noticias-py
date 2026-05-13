from scraper import scrape_hn
from storage import salvar, carregar
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--limite", type=int, default=10)
parser.add_argument("--listar", action="store_true")
args = parser.parse_args()

if args.listar:
    for i,n in enumerate(carregar(),1):
        print(f"{i:3}. [{n['fonte']}] {n['titulo']}")
        print(f"     {n['link']}")
else:
    print(f"Coletando {args.limite} notícias do Hacker News...")
    noticias = scrape_hn(args.limite)
    novas = salvar(noticias)
    print(f"  {novas} nova(s) salva(s) em noticias.json")
    for n in noticias:
        print(f"  • {n.titulo[:70]}")
