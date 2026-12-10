%%writefile eco_pay.py
"""Funciones principales del microservicio de pagos ECO-Pay."""

import re
from uuid import uuid4


def validar_cuenta(cuenta: str) -> bool:
    """Acepta identificadores alfanuméricos con guion; evita entradas sospechosas."""
    if not isinstance(cuenta, str):
        return False
    return bool(re.fullmatch(r"[A-Za-z0-9-]{3,30}", cuenta))


def procesar_pago(monto: float, cuenta_origen: str, cuenta_destino: str) -> dict:
    """Valida y prepara una transacción entre dos cuentas."""
    if isinstance(monto, bool) or not isinstance(monto, (int, float)):
        raise ValueError("El monto debe ser numérico.")
    if monto <= 0:
        raise ValueError("El monto debe ser positivo.")
    if not validar_cuenta(cuenta_origen):
        raise ValueError("La cuenta de origen está vacía o tiene un formato inválido.")
    if not validar_cuenta(cuenta_destino):
        raise ValueError("La cuenta de destino está vacía o tiene un formato inválido.")
    if cuenta_origen == cuenta_destino:
        raise ValueError("Las cuentas de origen y destino deben ser diferentes.")

    return {
        "estado": "APROBADO",
        "monto": float(monto),
        "cuenta_origen": cuenta_origen,
        "cuenta_destino": cuenta_destino,
        "transaccion_id": f"TXN-{uuid4().hex[:12].upper()}",
    }
