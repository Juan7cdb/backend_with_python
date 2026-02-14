import unittest


def mayor_edad(edad):
    if edad >= 18:
        return True

    else:
        return False


class cristalTest(unittest.TestCase):
    def mayor_edad_test(self):
        edad = 20
        resultado = mayor_edad(edad)
        self.assertEqual(resultado, True)

    def menor_edad_test(self):
        edad = 15
        resultado = mayor_edad(edad)
        self.assertEqual(resultado, False)


if __name__ == "__main__":
    unittest.main()