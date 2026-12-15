"""Tic-Tac-Toe für zwei Personen am selben Rechner."""

LINIEN = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def zeichne(felder: list[str]) -> None:
    zeilen = [" | ".join(felder[i:i+3]) for i in (0, 3, 6)]
    print("\n---------\n".join(zeilen))


def gewonnen(felder: list[str]) -> bool:
    return any(felder[a] == felder[b] == felder[c] for a, b, c in LINIEN)


def tic_tac_toe() -> None:
    felder = list("123456789")
    zeichne(felder)
    for zeichen in "XOXOXOXOX":
        while True:
            wahl = input(f"{zeichen} ist am Zug. Feld (1–9): ").strip()
            if len(wahl) == 1 and wahl in felder and wahl.isdigit():
                break
            print("Wähle ein freies Feld von 1 bis 9.")
        felder[int(wahl) - 1] = zeichen
        zeichne(felder)
        if gewonnen(felder):
            print(f"{zeichen} gewinnt!")
            return
    print("Unentschieden!")


if __name__ == "__main__":
    try:
        tic_tac_toe()
        while input("Noch eine Runde? (j/n) ").strip().lower() in ("j", "ja"):
            tic_tac_toe()
    except (EOFError, KeyboardInterrupt):
        print()
