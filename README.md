# Tic-Tac-Toe

Mein erstes kleines Python-Spiel. Zwei Personen setzen abwechselnd X und O, bis eine Reihe, Spalte oder Diagonale voll ist.

```text
X | 2 | O
---------
4 | X | 6
---------
O | 8 | 9
```

X gewinnt hier mit Feld 9.

## Spielen

Du brauchst Python 3.9 oder neuer. Weitere Pakete sind nicht nötig.

```sh
python tic-tac-toe.py
```

Wähle die Nummer eines freien Feldes und drücke die Eingabetaste. Mit `j` startest du nach dem Spiel eine weitere Runde.

[Browserfassung im Portfolio](https://ibuiltstuff.com/projekte/games) · Wähle dort Tic-Tac-Toe im Zeitstrahl.

## Tests

```sh
python -m unittest -v
```

Die Tests prüfen alle acht Gewinnlinien, ungültige Eingaben, ein Unentschieden, eine zweite Runde und einen Sieg im letzten Zug.
