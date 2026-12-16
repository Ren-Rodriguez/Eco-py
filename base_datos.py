
SALDOS_DB = {"CTA-001": 500.0, "CTA-002": 50.0}

def debitar_saldo(cuenta: str, monto: float) -> float:
    if cuenta not in SALDOS_DB or SALDOS_DB[cuenta] < monto:
        raise ValueError("Saldo insuficiente o cuenta inexistente.")
    SALDOS_DB[cuenta] -= monto
    return SALDOS_DB[cuenta]
