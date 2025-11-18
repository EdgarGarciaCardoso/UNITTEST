
import unittest
from app.calculate import suma, divide

class TestCalculos(unittest.TestCase):

    def setUp(self):
        
        self.a = 10
        self.b = 5

    def tearDown(self):
        
        pass

    def test_suma_positivos(self):
        resultado = suma(self.a, self.b)
        self.assertEqual(resultado, 15)

    def test_suma_negativos(self):
        self.assertEqual(suma(-1, -1), -2)

    def test_divide_valido(self):
        resultado = divide(self.a, self.b)
        self.assertEqual(resultado, 2)

    def test_divide_por_cero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(self.a, 0)

if __name__ == '__main__':
    unittest.main()
