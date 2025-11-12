
import pytest
# Importamos as funções que queremos testar do módulo 'calculadora'
from calculadora import somar, subtrair, multiplicar, dividir

# --- Testes para a função somar ---
def test_somar_numeros_positivos():
    # Verifica se 2 + 3 é igual a 5
    assert somar(2, 3) == 5

def test_somar_com_negativos():
    # Verifica se -1 + (-5) é igual a -6
    assert somar(-1, -5) == -6

def test_somar_com_zero():
    # Verifica se 10 + 0 é igual a 10
    assert somar(10, 0) == 10

# --- Testes para a função subtrair ---
def test_subtrair_positivos():
    assert subtrair(5, 2) == 3

def test_subtrair_com_resultado_negativo():
    assert subtrair(2, 5) == -3

# --- Testes para a função multiplicar ---
def test_multiplicar_positivos():
    assert multiplicar(4, 5) == 20

def test_multiplicar_com_negativo():
    assert multiplicar(-2, 3) == -6

def test_multiplicar_por_zero():
    assert multiplicar(99, 0) == 0

# --- Testes para a função dividir ---
def test_dividir_exata():
    assert dividir(10, 2) == 5

def test_dividir_com_float():
    # O resultado de 5/2 deve ser 2.5
    assert dividir(5, 2) == 2.5

# Teste para o caso de exceção (divisão por zero)
def test_dividir_por_zero_levanta_erro():

    # Utilizamos 'pytest.raises' para verificar se a função
    # levanta a exceção 'ValueError' com a mensagem esperada.
    with pytest.raises(ValueError, match="Não é possível dividir por zero!"):
        dividir(10, 0)