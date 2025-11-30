"""
Testes unitários para as funções do módulo app
"""
import unittest
from app import eh_par, contem_palavra, maior_idade, eh_palindromo


class TestApp(unittest.TestCase):
    """Classe de testes para as funções da aplicação"""

    def test_eh_par(self):
        """Testa a função eh_par com vários cenários"""
        # Casos positivos
        self.assertTrue(eh_par(4))      # Número par positivo
        self.assertTrue(eh_par(0))      # Zero é par
        self.assertTrue(eh_par(-2))     # Número par negativo
        self.assertTrue(eh_par(100))    # Número par grande
        
        # Casos negativos
        self.assertFalse(eh_par(7))     # Número ímpar positivo
        self.assertFalse(eh_par(-3))    # Número ímpar negativo
        self.assertFalse(eh_par(1))     # Número ímpar pequeno

    def test_contem_palavra(self):
        """Testa a função contem_palavra com vários cenários"""
        frase_teste = "Python é uma linguagem de programação poderosa"
        
        # Casos positivos
        self.assertTrue(contem_palavra(frase_teste, "Python"))
        self.assertTrue(contem_palavra(frase_teste, "poderosa"))     # Case-insensitive
        self.assertTrue(contem_palavra(frase_teste, "PROGRAMAÇÃO"))  # Maiúsculas
        self.assertTrue(contem_palavra("Hello World", "world"))      # Busca normal
        
        # Casos negativos
        self.assertFalse(contem_palavra(frase_teste, "Java"))        # Palavra não existe
        self.assertFalse(contem_palavra("", "Python"))               # Frase vazia
        self.assertFalse(contem_palavra(frase_teste, "javascript"))  # Palavra inexistente

    def test_maior_idade(self):
        """Testa a função maior_idade com vários cenários"""
        # Casos positivos
        self.assertTrue(maior_idade(18))     # Idade limite
        self.assertTrue(maior_idade(25))     # Acima do limite
        self.assertTrue(maior_idade(100))    # Idade avançada
        
        # Casos negativos
        self.assertFalse(maior_idade(17))    # Abaixo do limite
        self.assertFalse(maior_idade(0))     # Idade zero
        self.assertFalse(maior_idade(10))    # Criança

    def test_eh_palindromo(self):
        """Testa a função eh_palindromo com vários cenários"""
        # Casos positivos
        self.assertTrue(eh_palindromo("radar"))
        self.assertTrue(eh_palindromo("A base do teto desaba"))  # Com espaços
        self.assertTrue(eh_palindromo("Ame o poema"))           # Case-sensitive
        self.assertTrue(eh_palindromo("12321"))                 # Números
        
        # Casos negativos
        self.assertFalse(eh_palindromo("Python"))               # Não é palíndromo
        self.assertFalse(eh_palindromo("Não é palíndromo"))     # Frase normal
        self.assertFalse(eh_palindromo("12345"))                # Números não palíndromos


if __name__ == '__main__':
    # Executa todos os testes
    unittest.main(verbosity=2)