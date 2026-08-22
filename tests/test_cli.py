"""Testes da CLI do guardrail_kit."""

from guardrail_kit.cli import main


def test_check_pass(capsys):
    rc = main(["check", "--text", "texto limpo", "--no-pii"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "PASSOU" in out


def test_check_fail_pii(capsys):
    rc = main(["check", "--text", "email teste@x.com", "--no-pii", "--pii"])
    out = capsys.readouterr().out
    assert rc == 1
    assert "FALHOU" in out


def test_check_json_output(capsys):
    rc = main(["check", "--text", "cpf 123.456.789-00", "--json"])
    out = capsys.readouterr().out
    assert rc == 1
    assert '"passed": false' in out
