
import unittest
from src.calculatrice import division, puissance, moyenne

class TestCalculatrice(unittest.TestCase):

    # --- Tests division ---
    def test_division_entiers(self):
        self.assertEqual(division(10, 2), 5.0)

    def test_division_decimale(self):
        self.assertEqual(division(5, 2), 2.5)

    def test_division_par_zero(self):
        with self.assertRaises(ZeroDivisionError):
            division(10, 0)

    # --- Tests puissance ---
    def test_puissance_positive(self):
        self.assertEqual(puissance(2, 3), 8.0)

    def test_puissance_zero_exposant(self):
        self.assertEqual(puissance(5, 0), 1.0)

    def test_puissance_exposant_negatif(self):
        with self.assertRaises(ValueError):
            puissance(2, -2)

    # --- Tests moyenne ---
    def test_moyenne_valeurs(self):
        self.assertEqual(moyenne([2, 4, 6]), 4.0)

    def test_moyenne_liste_vide(self):
        with self.assertRaises(ValueError):
            moyenne([])

if __name__ == "__main__":
    unittest.main()