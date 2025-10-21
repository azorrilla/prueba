"""
Tests para el módulo calculadora
"""
import pytest
from calculadora import sumar, restar, multiplicar, dividir, potencia, factorial

def test_sumar():
    assert sumar(2, 3) == 5
    assert sumar(-1, 1) == 0
    assert sumar(0, 0) == 0

def test_restar():
    assert restar(5, 3) == 2
    assert restar(10, 15) == -5
    assert restar(0, 0) == 0

def test_multiplicar():
    assert multiplicar(3, 4) == 12
    assert multiplicar(-2, 5) == -10
    assert multiplicar(0, 100) == 0

def test_dividir():
    assert dividir(10, 2) == 5
    assert dividir(9, 3) == 3
    assert dividir(7, 2) == 3.5

def test_dividir_por_cero():
    with pytest.raises(ValueError):
        dividir(5, 0)

def test_potencia():
    assert potencia(2, 3) == 8
    assert potencia(5, 2) == 25
    assert potencia(10, 0) == 1

def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(6) == 720

def test_factorial_negativo():
    with pytest.raises(ValueError):
        factorial(-1)
