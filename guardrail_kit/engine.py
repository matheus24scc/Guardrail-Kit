"""Regras de validação e motor de guardrails."""

from __future__ import annotations

import re


class Rule:
    """Contrato de uma regra de guardrail."""

    name = "rule"

    def check(self, text: str) -> str | None:
        """Retorna None se ok, ou uma mensagem de violação."""
        raise NotImplementedError


class MaxLengthRule(Rule):
    name = "max_length"

    def __init__(self, max_len: int = 2000) -> None:
        self.max_len = max_len

    def check(self, text: str) -> str | None:
        if len(text) > self.max_len:
            return (
                f"texto com {len(text)} caracteres excede o limite de {self.max_len}"
            )
        return None


class BlocklistRule(Rule):
    name = "blocklist"

    def __init__(self, patterns: list[str] | None = None) -> None:
        self.patterns = [
            re.compile(p, re.IGNORECASE) for p in (patterns or [])
        ]

    def check(self, text: str) -> str | None:
        hits = []
        for pat in self.patterns:
            m = pat.search(text)
            if m:
                hits.append(m.group(0))
        if hits:
            return "termos bloqueados encontrados: " + ", ".join(hits)
        return None


class PIIRule(Rule):
    name = "pii"

    def __init__(self) -> None:
        self.patterns = {
            "email": re.compile(
                r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
            ),
            "phone": re.compile(
                r"(?:\+?55\s?)?(?:\(?\d{2}\)?\s?)?\d{4,5}-?\d{4}"
            ),
            "cpf": re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"),
        }

    def check(self, text: str) -> str | None:
        found = []
        for label, pat in self.patterns.items():
            if pat.search(text):
                found.append(label)
        if found:
            return "PII detectada: " + ", ".join(found)
        return None


class Guard:
    """Aplica várias regras e decide se o texto passa."""

    def __init__(self, rules: list[Rule] | None = None) -> None:
        self.rules = rules or [
            MaxLengthRule(2000),
            BlocklistRule([]),
            PIIRule(),
        ]

    def check(self, text: str) -> dict:
        violations = []
        for rule in self.rules:
            detail = rule.check(text)
            if detail:
                violations.append({"rule": rule.name, "detail": detail})
        return {
            "passed": len(violations) == 0,
            "violations": violations,
        }
