import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SPIEL = Path(__file__).with_name("tic-tac-toe.py")


class TicTacToeTest(unittest.TestCase):
    def spiele(self, *antworten):
        ausgabe = io.StringIO()
        with patch("builtins.input", side_effect=antworten), redirect_stdout(ausgabe):
            runpy.run_path(str(SPIEL), run_name="__main__")
        return ausgabe.getvalue()

    def test_alle_gewinnlinien(self):
        gewonnen = runpy.run_path(str(SPIEL))["gewonnen"]
        for linie in ("123", "456", "789", "147", "258", "369", "159", "357"):
            with self.subTest(linie=linie):
                self.assertTrue(gewonnen(["X" if i in linie else i for i in "123456789"]))

    def test_fehleingaben_kosten_keinen_zug(self):
        ausgabe = self.spiele("", "0", "10", "x", "1", "1", "X", "4", "2", "5", "3", "n")
        self.assertEqual(ausgabe.count("Wähle ein freies Feld"), 6)
        self.assertIn("X gewinnt!", ausgabe)

    def test_unentschieden_und_neue_runde(self):
        ausgabe = self.spiele(*"123546879", "ja", *"142576", "n")
        self.assertEqual(ausgabe.count("Unentschieden!"), 1)
        self.assertIn("O gewinnt!", ausgabe)

    def test_sieg_im_letzten_zug(self):
        ausgabe = self.spiele(*"123456879", "n")
        self.assertIn("X gewinnt!", ausgabe)
        self.assertNotIn("Unentschieden!", ausgabe)


if __name__ == "__main__":
    unittest.main()
