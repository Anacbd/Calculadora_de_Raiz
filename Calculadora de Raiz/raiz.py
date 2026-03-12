import math

# ==============================
# CONFIGURAÇÃO DE LIMITES
# ==============================

MAX_BASE = 1_000_000     # Limite máximo permitido para x
MAX_INDICE = 1_000       # Limite máximo permitido para n


# ==============================
# FUNÇÃO PRINCIPAL
# ==============================

def raiz_generica(x: float, n: float) -> float:
    """
    Calcula a raiz n-ésima de x.

    Fórmula geral:
        raiz_n(x) = x ** (1/n)

    Regras implementadas:
    - n não pode ser zero
    - raiz par de número negativo não pertence aos reais
    - valores devem ser numéricos
    - limite máximo de cálculo
    - proteção contra NaN e infinito
    """

    # ------------------------------
    # Validação de tipo
    # ------------------------------
    if not isinstance(x, (int, float)) or not isinstance(n, (int, float)):
        raise TypeError("Os valores devem ser numéricos.")

    # ------------------------------
    # Proteção contra NaN e infinito
    # ------------------------------
    if math.isnan(x) or math.isnan(n):
        raise ValueError("Valores não podem ser NaN.")

    if math.isinf(x) or math.isinf(n):
        raise ValueError("Valores não podem ser infinitos.")

    # ------------------------------
    # Limite de segurança
    # ------------------------------
    if abs(x) > MAX_BASE:
        raise ValueError(f"O valor de x excede o limite permitido ({MAX_BASE}).")

    if abs(n) > MAX_INDICE:
        raise ValueError(f"O índice excede o limite permitido ({MAX_INDICE}).")

    # ------------------------------
    # Índice zero
    # ------------------------------
    if n == 0:
        raise ValueError("O índice da raiz não pode ser zero.")

    # ------------------------------
    # Raiz par de número negativo
    # ------------------------------
    if x < 0 and n % 2 == 0:
        raise ValueError("Raiz par de número negativo não pertence aos reais.")

    # ------------------------------
    # Cálculo
    # ------------------------------
    try:
        # Caso específico: raiz quadrada
        if n == 2:
            resultado = math.sqrt(x)
        else:
            resultado = x ** (1/n)

        # Verifica overflow no resultado
        if math.isinf(resultado):
            raise OverflowError("Resultado excede limite numérico.")

        return resultado

    except OverflowError:
        raise OverflowError("Número muito grande para cálculo.")