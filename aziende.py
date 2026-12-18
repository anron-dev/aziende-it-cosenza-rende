"""Compitino 1 — Database Python/SQL delle aziende IT di Cosenza/Rende.

Avvio:  python aziende.py
Crea aziende.db (SQLite, nessuna installazione) con le 5 aziende gia'
verificate insieme e stampa tre query di esempio.
I campi "da verificare" sono volutamente vuoti: riempirli e' l'esercizio.
"""
import sqlite3

AZIENDE = [
    # nome, citta, tecnologie note, note
    ("NTT Data", "Cosenza/Rende", "Angular, Java/Spring Boot, .NET/C#",
     "Team Angular full-stack, Java, .NET e mobile (voce amico NTT, 14/12)"),
    ("IET", "Rende", "da verificare", ""),
    ("Internet & Idee", "Cosenza", "da verificare", "Sede HQ a Cosenza"),
    ("Lutech", "Rende", "da verificare", ""),
    ("Innovaway", "Cosenza", "da verificare", ""),
]


def crea_db(conn):
    conn.execute("DROP TABLE IF EXISTS aziende")
    conn.execute("""
        CREATE TABLE aziende (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL UNIQUE,
            citta TEXT NOT NULL,
            tecnologie TEXT,
            note TEXT,
            candidature TEXT DEFAULT 'non ancora'
        )""")
    conn.executemany(
        "INSERT INTO aziende (nome, citta, tecnologie, note) VALUES (?, ?, ?, ?)",
        AZIENDE,
    )
    conn.commit()


def mostra(titolo, righe):
    print(f"\n== {titolo} ==")
    for r in righe:
        print(" | ".join(str(x) for x in r))


def main():
    conn = sqlite3.connect("aziende.db")
    crea_db(conn)
    mostra("Tutte le aziende",
           conn.execute("SELECT nome, citta, tecnologie FROM aziende ORDER BY nome"))
    mostra("Chi usa Angular (o da verificare)",
           conn.execute("""SELECT nome FROM aziende
                           WHERE tecnologie LIKE '%Angular%'
                              OR tecnologie = 'da verificare'"""))
    mostra("Conteggio per citta",
           conn.execute("SELECT citta, COUNT(*) FROM aziende GROUP BY citta"))
    conn.close()
    print("\nDatabase creato: aziende.db")


if __name__ == "__main__":
    main()
