"""
Módulo principal com as funções da aplicação
"""

def eh_par(numero):
    """
    Verifica se um número é par
    
    Args:
        numero (int): Número a ser verificado
        
    Returns:
        bool: True se for par, False se for ímpar
    """
    return numero % 2 == 0


def contem_palavra(frase, palavra):
    """
    Verifica se uma palavra está contida em uma frase (case-insensitive)
    
    Args:
        frase (str): Texto onde buscar
        palavra (str): Palavra a ser encontrada
        
    Returns:
        bool: True se a palavra estiver na frase, False caso contrário
    """
    return palavra.lower() in frase.lower()


def maior_idade(idade):
    """
    Verifica se é maior de idade (>=18)
    
    Args:
        idade (int): Idade a ser verificada
        
    Returns:
        bool: True se for maior de idade, False caso contrário
    """
    return idade >= 18


def eh_palindromo(texto):
    """
    Verifica se um texto é palíndromo (ignorando espaços e capitalização)
    
    Args:
        texto (str): Texto a ser verificado
        
    Returns:
        bool: True se for palíndromo, False caso contrário
    """
    texto_limpo = texto.replace(" ", "").lower()
    return texto_limpo == texto_limpo[::-1]


# Exemplos de uso
if __name__ == "__main__":
    print("=== Demonstração das Funções ===")
    print(f"eh_par(4): {eh_par(4)}")
    print(f"eh_par(7): {eh_par(7)}")
    print(f"contem_palavra('Python é legal', 'python'): {contem_palavra('Python é legal', 'python')}")
    print(f"maior_idade(20): {maior_idade(20)}")
    print(f"maior_idade(16): {maior_idade(16)}")
    print(f"eh_palindromo('radar'): {eh_palindromo('radar')}")
    print(f"eh_palindromo('python'): {eh_palindromo('python')}")