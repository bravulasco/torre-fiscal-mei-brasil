"""Calculadora e monitor de enquadramento MEI 2026 & Fator R Simples Nacional."""

from __future__ import annotations

MEI_ANNUAL_LIMIT_BRL = 81000.0


def analyze_fiscal_health(annual_revenue_brl: float, payroll_12m_brl: float = 0.0) -> dict[str, float | str | bool]:
    """Calcula uso do teto MEI 2026, projeção mensal e enquadramento Fator R (Anexo III vs Anexo V)."""
    if annual_revenue_brl < 0 or payroll_12m_brl < 0:
        raise ValueError("Valores financeiros não podem ser negativos.")
    pct_used = round((annual_revenue_brl / MEI_ANNUAL_LIMIT_BRL) * 100.0, 2)
    remaining = round(max(0.0, MEI_ANNUAL_LIMIT_BRL - annual_revenue_brl), 2)
    fator_r = round((payroll_12m_brl / annual_revenue_brl), 4) if annual_revenue_brl > 0 else 0.0
    if annual_revenue_brl > MEI_ANNUAL_LIMIT_BRL:
        regime = "ME Simples Nacional"
    elif pct_used >= 80.0:
        regime = "Alerta: Próximo do Teto MEI (planejar transição para ME)"
    else:
        regime = "MEI Regular"
    simples_anexo = "Anexo III (~6.0%)" if fator_r >= 0.28 else "Anexo V (~15.5%)"
    return {
        "mei_limit_brl": MEI_ANNUAL_LIMIT_BRL,
        "pct_used": pct_used,
        "remaining_brl": remaining,
        "fator_r": fator_r,
        "fator_r_ok": fator_r >= 0.28,
        "regime_status": regime,
        "simples_anexo": simples_anexo,
    }
