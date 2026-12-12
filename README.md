# Moka

Moka is a local-first **project and task management** system for human
developers and AI coding agents. It exposes one consistent interface to
create and organize projects, register tasks, and retrieve task
information — so external harnesses (OpenCode, Codex, Claude, any
MCP-compatible client) fetch only the relevant task instead of loading
every document. Moka manages tasks only; the harnesses execute the work,
and ordinary task registration consumes no LLM tokens.

**Status:** early development. The full specification lives in
[`.agents/specs/GENERAL_SPECIFICATION.md`](.agents/specs/GENERAL_SPECIFICATION.md),
and the architecture implementation contract in
[`.agents/specs/moka-architecture.md`](.agents/specs/moka-architecture.md).

## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)

## Run

```bash
uv sync
uv run moka
```

## Tests

```bash
uv run --no-sync python -m unittest discover -s tests -p "test_*.py"
```

## License

GPL-3.0-or-later — see [`LICENSE`](LICENSE).
