
import time
from eco_pay import procesar_pago

def test_rendimiento_carga():
    t_inicio = time.time()

    for i in range(500):
        res = procesar_pago(10.0, "CTA-001", "CODIGO_ECO2026")
        assert res["estado"] == "APROBADO"

    t_total = time.time() - t_inicio
    promedio_ms = (t_total / 500) * 1000

    print(f"\nLatencia promedio: {promedio_ms:.4f} ms")
    assert promedio_ms < 1.0
