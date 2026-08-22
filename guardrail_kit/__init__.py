"""guardrail_kit - guardrails de texto para pipelines de IA."""

__version__ = "0.1.0"

from .engine import Guard, MaxLengthRule, BlocklistRule, PIIRule  # noqa: F401

__all__ = ["Guard", "MaxLengthRule", "BlocklistRule", "PIIRule", "__version__"]
