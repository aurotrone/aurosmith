# Aurosmith

Aurosmith is a multi-agent framework that runs like a software company: product managers, architects, engineers and QA agents role-play together to turn one line of intent into a working project.

Give it an idea and it produces documents, diagrams, code, and tests through an SOP-driven pipeline where each agent plays a defined role.

## Features

- **Role-based pipeline**: PM, architect, engineer, QA roles hand work to each other
- **SOP-driven**: standardized operating procedures make output predictable
- **Write working code**: code is written, reviewed, and executed by the agents themselves
- **Multiple providers**: OpenAI, Anthropic, Gemini, Ollama, Zhipu and more
- **Web UI**: run projects through a browser interface

## Install

Python 3.10+:

```bash
git clone https://github.com/aurotrone/aurosmith.git
cd aurosmith
pip install -e .
```

Configure your API keys in `config/config2.yaml` (copy from `config/config2.example.yaml`).

## Quick start

```bash
aurosmith "Write a snake game in pygame"
```

The agents take it from there: requirements, design, code, and a runnable project in the workspace folder.

## Docs

Full documentation lives in `docs/`.

## License

MIT. See [LICENSE](./LICENSE).
