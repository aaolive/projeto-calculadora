

def somar(a, b):
    """Retorna a soma de a e b."""
    return a + b

def subtrair(a, b):
    """Retorna a subtração de a por b."""
    return a - b

def multiplicar(a, b):
    """Retorna a multiplicação de a por b."""
    return a * b

def dividir(a, b):
    """Retorna a divisão de a por b. Levanta um erro se b for zero."""
    if b == 0:
        # É importante levantar uma exceção para tratar o caso de divisão por zero
        raise ValueError("Não é possível dividir por zero!")
    return a / b