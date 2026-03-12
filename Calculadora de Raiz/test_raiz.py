import pytest
import math
from raiz import raiz_generica


# =====================================
# TESTES DE CASOS VÁLIDOS
# =====================================

@pytest.mark.parametrize("x, n, esperado", [
    (9, 2, 3),
    (8, 3, 2),
    (16, 4, 2),
    (25, 2, 5),
    (1, 5, 1),
])
def test_raizes_validas(x, n, esperado):
    assert math.isclose(raiz_generica(x, n), esperado, rel_tol=1e-9)


# =====================================
# TESTE: índice zero
# =====================================

def test_indice_zero():
    with pytest.raises(ValueError):
        raiz_generica(5, 0)


# =====================================
# TESTE: raiz par de número negativo
# =====================================

def test_raiz_par_negativo():
    with pytest.raises(ValueError):
        raiz_generica(-16, 2)


# =====================================
# TESTE: tipo inválido
# =====================================

@pytest.mark.parametrize("x, n", [
    ("abc", 2),
    (10, "xyz"),
    (None, 2),
    (True, 2),
])
def test_tipo_invalido(x, n):
    with pytest.raises(TypeError):
        raiz_generica(x, n)


# =====================================
# TESTE: NaN e infinito
# =====================================

def test_nan():
    with pytest.raises(ValueError):
        raiz_generica(math.nan, 2)


def test_infinito():
    with pytest.raises(ValueError):
        raiz_generica(math.inf, 2)


# =====================================
# TESTE: limite máximo
# =====================================

def test_limite_base():
    with pytest.raises(ValueError):
        raiz_generica(1_000_001, 2)


def test_limite_indice():
    with pytest.raises(ValueError):
        raiz_generica(10, 1_001)