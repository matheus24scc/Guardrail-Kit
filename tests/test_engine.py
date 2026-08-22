"""Testes do motor de guardrails."""

from guardrail_kit.engine import (
    Guard,
    MaxLengthRule,
    BlocklistRule,
    PIIRule,
)


def test_clean_text_passes():
    g = Guard()
    res = g.check("Um texto perfeitamente inofensivo sobre gatos.")
    assert res["passed"] is True
    assert res["violations"] == []


def test_pii_detected():
    g = Guard()
    res = g.check("Contato: joana@exemplo.com e tel 1198765-4321")
    assert res["passed"] is False
    names = {v["rule"] for v in res["violations"]}
    assert "pii" in names


def test_blocklist_regex():
    g = Guard([BlocklistRule([r"\bsegredo\b", r"DROP\s+TABLE"])])
    res = g.check("vamos DROP TABLE users agora")
    assert res["passed"] is False
    assert res["violations"][0]["rule"] == "blocklist"


def test_max_length():
    g = Guard([MaxLengthRule(10)])
    res = g.check("texto longo demais")
    assert res["passed"] is False
    assert res["violations"][0]["rule"] == "max_length"


def test_no_pii_flag_disables_rule():
    from guardrail_kit.engine import Guard as G
    g = G([PIIRule()])
    assert g.check("joana@exemplo.com")["passed"] is False
