# Scraper de Notícias

> 🟡 Pleno — Coleta notícias do Hacker News, remove duplicatas e salva em JSON

## Diagrama

```mermaid
flowchart TD
    A([main.py]) --> B{--listar?}
    B -->|Sim| C[Ler noticias.json]
    C --> D[Exibir lista]
    B -->|Não| E[scrape_hn]
    E --> F[GET HackerNews]
    F --> G[BeautifulSoup parse]
    G --> H[Lista de Noticias]
    H --> I[storage.salvar]
    I --> J{Já existe?}
    J -->|Sim| K[Ignorar]
    J -->|Não| L[Appended ao JSON]
```

## Tecnologias

- Python 3.11+
- requests
- BeautifulSoup4
- lxml

## Como usar

```bash
pip install -r requirements.txt
python main.py --limite 20
python main.py --listar
```

## Estrutura

```
scraper-noticias-py/
├── scraper.py
├── storage.py
├── main.py
└── requirements.txt
```
