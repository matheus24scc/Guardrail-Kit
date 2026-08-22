# Guardrail‑Kit

Guardrails para IA em linha de comando — valide texto contra filtros de
**blocklist (regex)**, **tamanho** e **PII**, dizendo se ele passou ou falhou.
**Zero dependências de terceiros.**

> Nota: o README anterior descrevia um design hipotético (Rust/Wasm). Este
> repositório agora é um CLI Python real e autocontido, conforme o propósito
> atribuído.

## O que ele faz

Subcomando `check`:

- **tamanho** — recusa textos acima de `--max-length` (padrão 2000).
- **blocklist** — recusa textos que casem com regex de `--block` (repetível).
- **PII** — detecta e-mail, telefone e CPF (desligável com `--no-pii`).

Código de saída: `0` = passou, `1` = falhou (ideal para pipelines).

## Instalação

```bash
pip install .
```

## Uso

```bash
# ajuda
Guardrail-Kit --help
Guardrail-Kit check --help

# validar texto direto
Guardrail-Kit check --text "Proposta de parceria" --no-pii

# bloquear termos com regex
Guardrail-Kit check --text "apague tudo" -b "apague" --no-pii

# saída JSON para automação
Guardrail-Kit check --text "joana@exemplo.com" --json

# via stdin + desativar PII
echo "texto qualquer" | Guardrail-Kit check --no-pii
```

## Testes

```bash
pip install -e . pytest
pytest -q
```

## CI

GitHub Actions (` .github/workflows/ci.yml`) roda a matrix Python
3.11 / 3.12 / 3.13 / 3.14 com `pip install -e . pytest` + smoke `Guardrail-Kit --help`.
