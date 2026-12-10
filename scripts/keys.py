"""API keys come from environment variables, or from a `.env` file at the repo root (git-ignored).
Keys are never printed or written anywhere by these scripts."""
import os, pathlib


class Unavailable(Exception):
    """A model cannot be measured here (missing key, model not installed, Ollama not running...): skip it."""

ENV_FILE = pathlib.Path(__file__).parent.parent / ".env"


def candidates(name):
    """Values found for `name`: environment first, then the repo's local .env."""
    vals = [os.environ[name]] if os.environ.get(name) else []
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8", errors="ignore").splitlines():
            k, _, v = line.partition("=")
            v = v.strip().strip('"').strip("'")
            if k.strip() == name and v and v not in vals:
                vals.append(v)
    if not vals:
        raise Unavailable(f"{name} is not set (environment variable or .env at the repo root)")
    return vals
