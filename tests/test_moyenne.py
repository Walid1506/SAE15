import statistics
import unittest

from moyenne import ecarType, moyenneL


class TestStatistiques(unittest.TestCase):
    def test_moyenne(self):
        self.assertEqual(moyenneL([10, 20, 30]), 20)
        self.assertAlmostEqual(moyenneL([0.25, 0.5]), 0.375)

    def test_moyenne_liste_vide(self):
        with self.assertRaises(ValueError):
            moyenneL([])

    def test_ecart_type(self):
        valeurs = [2, 4, 4, 4, 5, 5, 7, 9]
        self.assertAlmostEqual(ecarType(valeurs), 2.0)
        self.assertAlmostEqual(ecarType(valeurs), statistics.pstdev(valeurs))

    def test_ecart_type_constant(self):
        self.assertEqual(ecarType([3, 3, 3]), 0)


if __name__ == "__main__":
    unittest.main()
