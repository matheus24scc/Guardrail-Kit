# Guardrail‑Kit

Extensible, open‑source framework for applying runtime guardrails (input validation, output filtering, hallucination detection) to any LLM pipeline.

## Core Innovation

Guardrail‑Kit introduces a pluggable policy engine powered by WebAssembly (Wasm), enabling safety rules to be updated **hot‑swap style** without redeploying the model service. Policies are written in any language that compiles to Wasm (Rust, AssemblyScript, TinyGo, etc.), making the system language‑agnostic and future‑proof. This design invites contributions across the ecosystem—policy authors, SDK maintainers, and telemetry experts can collaborate independently while composing a cohesive safety layer.

## Tech Stack

- **Runtime**: Rust + WasmEdge (lightweight, secure Wasm runtime)
- **Bindings**: Python bindings for seamless LLM integration
- **API**: FastAPI for high‑performance async serving
-async API gateway
- **Observability**: Prometheus metrics + Grafana dashboards for real‑time monitoring
- **Tooling**: Cargo, pip, Docker for consistent developer experience

## Getting Started

### Prerequisites
- Rust 1.70+ (for policy development)
- Python 3.9+ (for SDK and API server)
- WasmEdge 0.14.0+ (runtime)
- Docker (optional, for containerized deployment)

### Installation
```bash
# Clone the repository
git clone https://github.com/your-org/guardrail-kit.git
cd guardrail-kit

# Install Rust toolchain (if needed)
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh

# Install Python dependencies
pip install -r requirements.txt

# Build Wasm policies (example)
cd policies/examples
cargo build --target wasm32-wasi --release
```

### Usage
```python
from guardrail_kit import Guardrail, PolicyEngine

# Initialize engine with Wasm policies
engine = PolicyEngine.from_directory("./policies")

# Wrap your LLM call
guardrail = Guardrail(engine)

def my_llm_pipeline(prompt: str) -> str:
    # Your LLM invocation here
    return llm.generate(prompt)

# Guarded execution
safe_output = guardrail.guard(my_llm_prompt, user_input)
```
See the [examples](./examples) directory for end‑to-end demos (text classification, RAG pipelines, chatbots).

## Roadmap

| Quarter | Milestones |
|---------|------------|
| **Q3 2026** | • Python SDK v1.0<br>• Basic policy sandbox (input validation, profanity filter)<br>• Prometheus metrics endpoint |
| **Q4 2026** | • Hallucination detection policies (entropy‑based)<br>• Grafana dashboard templates<br>• Python FastAPI server template |
| **Q1 2027** | • Go and Rust SDKs<br>• Policy hub (Wasmpack‑style registry)<br>• Role‑based access control (RBAC) for policies |
| **Q2 2027** | • Adaptive policy tuning via RLHF<br>• Enterprise audit logging (JSON‑log, SIEM)<br>• Kubernetes operator for zero‑downtime policy updates |

## Contributing

We welcome contributions from the community! Whether you’re a policy writer, SDK developer, or observability expert, there’s a place for you.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-policy`)
3. Commit your changes (`git commit -am "Add ..."`)
4. Push to the branch (`git push origin feature/amazing-policy`)
5. Open a Pull Request

Please read our [Contributing Guide](CONTRIBUTING.md) for details on our code of conduct, style guides, and the process for submitting pull requests.

## License

Guardrail‑Kit is licensed under the [Apache License 2.0](LICENSE).

## Acknowledgments

- The [WasmEdge](https://wasmedge.org/) team for their innovative runtime
- The [Rust](https://www.rust-lang.org/) and [Python](https://www.python.org/) communities for foundational tooling
- Inspiration from [Guardrails AI](https://github.com/guardrails-ai/guardrails) and [LangChain](https://github.com/langchain-ai/langchain)
- All contributors who have helped shape this project

---  
*Built with ❤️ for safer, more responsible AI.*

## Status (checkup 2026-08-18)
> Revisado na campanha de repo-checkup. Relatorio completo: `~/repo-checkup/reports/Guardrail-Kit.md` (local do mantenedor, nao no repo).
- **Build/Install**: scaffold/referencia sem build (sem package.json / pyproject.toml / go.mod)
- **Smoke test**: N/A (repo sem codigo-fonte para executar)
- **Para rodar de ponta-a-ponta precisa de**: nenhum servico externo
- **Inconsistencias conhecidas (README vs codigo)**: nenhuma
- **Seguranca**: sem vulns altas remediadas automaticamente
- **Estado resumido**: scaffold/referencia sem aplicacao para rodar — repo ainda nao possui codigo-fonte real (so documentacao/community)
