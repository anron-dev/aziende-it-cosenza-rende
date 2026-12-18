"""Database Python/SQL delle aziende IT di Cosenza/Rende.

Avvio: python3 aziende.py
Crea aziende.db (SQLite) con cinque aziende verificate con fonte
(2026-12-18) e stampa tre query di esempio.
"""
import sqlite3

AZIENDE = [
    ("NTT Data", "Cosenza/Rende", "Angular, Java/Spring Boot, .NET/C#",
     "Sede Cosenza; junior diploma tecnico, tirocinio/apprendistato; fonte NTT 2026-12-18",
     "https://it.nttdata.com"),
    ("IET", "Rende", "AI/ML, Big Data, Cloud/DevOps, microservizi/microfrontend",
     "Sede operativa Rende Via A. Magno 8; junior position su careers.iet.it; fonte iet.it 2026-12-18",
     "https://careers.iet.it"),
    ("Internet & Idee", "Cosenza", "QA/Testing, Security, Enterprise, Big Data, Web/Mobile",
     "HQ Cosenza Piazza Europa 9; fonte internet-idee.net 2026-12-18",
     "https://www.internet-idee.net/it/professionisti-candidatura.php"),
    ("Lutech", "Rende", "AI/GenAI LLM, Data Databricks/Fabric, SAP",
     "Sede Cosenza/Rende ibrido; fonte lutech.group 2026-12-18",
     "https://lutech.group/it/careers"),
    ("Innovaway", "Cosenza", "IT Service Management, sviluppo software, Angular, help desk",
     "Sede Cosenza; fonte innovaway.it 2026-12-18",
     "https://www.innovaway.it"),
]

def main():
    conn = sqlite3.connect("aziende.db")
    conn.execute("DROP TABLE IF EXISTS aziende")
    conn.execute("""CREATE TABLE aziende (
        id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE,
        citta TEXT NOT NULL, tecnologie TEXT, note TEXT,
        candidature TEXT DEFAULT 'non ancora', link_carriere TEXT)""")
    conn.executemany(
        "INSERT INTO aziende (nome, citta, tecnologie, note, link_carriere) VALUES (?, ?, ?, ?, ?)",
        AZIENDE)
    conn.commit()
    for titolo, q in [
        ("Tutte le aziende", "SELECT nome, citta, tecnologie FROM aziende ORDER BY nome"),
        ("Da candidare, per citta",
         "SELECT nome, citta FROM aziende WHERE candidature = 'non ancora' ORDER BY citta, nome"),
        ("Conteggio per citta", "SELECT citta, COUNT(*) FROM aziende GROUP BY citta"),
    ]:
        print(f"\n== {titolo} ==")
        for r in conn.execute(q):
            print(" | ".join(str(x) for x in r))
    conn.close()
    print("\nDatabase creato: aziende.db")

if __name__ == "__main__":
    main()
