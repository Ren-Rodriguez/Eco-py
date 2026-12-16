
from eco_pay import procesar_pago
from base_datos import debitar_saldo

def test_flujo_e2e_matricula():
    res = procesar_pago(50.0, "CTA-001", "CODIGO_ECO2026")
    assert res["estado"] == "APROBADO"
    saldo = debitar_saldo("CTA-001", 50.0)
    assert saldo >= 0
