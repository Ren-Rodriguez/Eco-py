
import pytest
from eco_pay import procesar_pago
from base_datos import debitar_saldo, SALDOS_DB

def test_integracion_pago_exitoso():
    pago = procesar_pago(200.0, "CTA-001", "CODIGO_ECO2026")
    assert pago["estado"] == "APROBADO"
    saldo_nuevo = debitar_saldo("CTA-001", 200.0)
    assert saldo_nuevo == 300.0
