# Installing the portable UXEVRA package

UXEVRA has no paid dependency and no host-specific installer. Use a checked-out
release tag or a release bundle, then give your host access to the repository
folder so it can read `SKILL.md` and the referenced Markdown files.

## Claude / Claude Code

Place or link the release folder in the skills location configured by your
Claude environment. Start a fresh project task and ask it to read `SKILL.md`.
Do not count copying the files as verification: complete the smoke test.

## Google Antigravity

Add the release folder to the active project/workspace according to the
environment's current custom-instruction or skills mechanism. Ask the session
to read `SKILL.md`; confirm it can open the routed reference before trusting
the installation.

## ChatGPT / Codex fallback

Attach or provide the release folder, paste `SKILL.md` if file access is not
available, and ask the agent to follow its progressive-loading sequence. The
Codex adapter is additive to the current workspace/tool permissions.

No adapter authorizes web access, external writes, or persistence merely from
its name. Use `docs/SMOKE-TESTS.md` to record actual results.

For local validation before a host test, run `python -B scripts/verify_release.py`. Outputs default to an external temporary directory; use `--output` and `--json` only outside the installed skill. The verifier uses a scratch copy, and checks source integrity. Use `python -B -m unittest discover -s tests -v` in a scratch copy for standalone tests. The bundle now includes Python utilities, scripts, tests, examples and a SHA-256 source manifest. Git commit identity is included when built from a recognizable Git checkout; otherwise it is unknown. No live-host acceptance is implied.
