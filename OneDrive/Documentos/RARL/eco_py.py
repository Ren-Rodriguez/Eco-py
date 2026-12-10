# Crear modulo eco_pay.py
code_eco_pay = '''
"""Modulo de procesamiento de pagos ECO-Pay v1.0"""

def procesar_pago(monto: float, cuenta_origen: str, codigo_validacion: str) -> dict:
    if not codigo_validacion or codigo_validacion != "CODIGO_ECO2026":
        raise ValueError("Error: Codigo de verificacion invalido.")
    if not cuenta_origen or not isinstance(cuenta_origen, str):
        raise ValueError("Error: La cuenta debe ser texto.")
    if monto <= 0 or monto > 10000:
        raise ValueError("Error: Monto fuera de rango permitido (1 - 10000).")

    return {
        "estado": "APROBADO",
        "monto": monto,
        "cuenta": cuenta_origen,
        "transaccion_id": f"TXN-{len(cuenta_origen) * 1000 + int(monto)}"
    }
'''

with open("eco_pay.py", "w", encoding="utf-8") as f:
    f.write(code_eco_pay)
print("Archivo eco_pay.py creado exitosamente.")