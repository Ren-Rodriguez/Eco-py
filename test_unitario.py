
import pytest
from eco_pay import procesar_pago

CODIGO_VALIDO = "CODIGO_ECO2026"

def test_pago_exitoso():
    res = procesar_pago(150.0, "CTA-001", CODIGO_VALIDO)
    assert res["estado"] == "APROBADO"
    assert res["monto"] == 150.0

def test_pago_monto_invalido():
    with pytest.raises(ValueError):
        procesar_pago(-50.0, "CTA-001", CODIGO_VALIDO)
