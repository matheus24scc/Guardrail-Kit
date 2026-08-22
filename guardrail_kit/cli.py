"""CLI do guardrail_kit: check."""

from __future__ import annotations

import argparse
import json
import sys

from .engine import Guard, MaxLengthRule, BlocklistRule, PIIRule


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="Guardrail-Kit",
        description="Valida texto contra filtros de guardrail.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("check", help="Valida um texto.")
    p.add_argument("--text", "-t", default=None, help="Texto a validar.")
    p.add_argument(
        "--max-length",
        type=int,
        default=2000,
        help="Limite de caracteres (0 = sem limite).",
    )
    p.add_argument(
        "--block",
        "-b",
        action="append",
        default=[],
        help="Regex da blocklist (repetível).",
    )
    p.add_argument(
        "--pii",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Ativa/desativa detecção de PII (--no-pii desliga).",
    )
    p.add_argument(
        "--json",
        action="store_true",
        help="Saída em JSON (útil para automação).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.cmd == "check":
        text = args.text if args.text is not None else sys.stdin.read()
        rules = []
        if args.max_length > 0:
            rules.append(MaxLengthRule(args.max_length))
        if args.block:
            rules.append(BlocklistRule(args.block))
        if args.pii:
            rules.append(PIIRule())
        result = Guard(rules).check(text)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            status = "PASSOU" if result["passed"] else "FALHOU"
            print(f"Resultado: {status}")
            for v in result["violations"]:
                print(f"  - [{v['rule']}] {v['detail']}")
        return 0 if result["passed"] else 1

    parser.error("subcomando desconhecido")
    return 2


if __name__ == "__main__":
    sys.exit(main())
