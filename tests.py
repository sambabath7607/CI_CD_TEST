from django.test import TestCase
class MonPremierTest(TestCase):

    def test_addition(self):
        # 1. Préparer
        a = 2
        b = 2
        # 2. Faire l'action
        resultat = a + b
        # 3. Comparer : obtenu, attendu
        self.assertEqual(resultat, 4)

    def test_qui_echoue(self):
        self.assertEqual(2 + 2, 4)