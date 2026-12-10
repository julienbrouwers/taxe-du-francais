"""Reproduce every published measurement that can be run on this machine, then compare.

For each model of the published results: the French tax on the 68 pairs, then the numbers &
typography, casing and UPPERCASE tests where the article reports them.
- Local models: a model that is not installed in Ollama is skipped (install it with `ollama pull`).
- Cloud models: a provider without a key in .env is skipped. Token counting is free on OpenAI,
  Gemini and Claude; Mistral needs a 1-token completion per text (a few cents in total).
Already measured counts are not redone. Results go to my_results/.

Usage: python scripts/run_all.py            everything available
       python scripts/run_all.py local      local models only
       python scripts/run_all.py cloud      cloud models only
"""
import csv, json, sys, pathlib, urllib.request
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from paths import REFERENCE  # noqa: E402
import count_tokens, count_tokens_api, numbers_typo, case_variants, case_corpus, compare  # noqa: E402


def published():
    """provider -> models, and the published models of each extra test."""
    by_provider = defaultdict(list)
    for p in sorted(REFERENCE.glob("counts*.csv")):
        provider = p.stem.removeprefix("counts").removeprefix("_") or "local"
        for r in csv.DictReader(p.open(encoding="utf-8")):
            if r["model"] not in by_provider[provider]:
                by_provider[provider].append(r["model"])
    provider_of = {m: p for p, ms in by_provider.items() for m in ms}
    tests = {}
    for test, pattern in (("numbers_typo", "numbers_typo_*.csv"), ("case_variants", "case_variants.csv"),
                          ("case_corpus", "case_corpus.csv")):
        ms = []
        for p in sorted(REFERENCE.glob(pattern)):
            for r in csv.DictReader(p.open(encoding="utf-8")):
                if r["model"] not in ms:
                    ms.append(r["model"])
        tests[test] = ms
    return by_provider, provider_of, tests


def installed_ollama_models():
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=10) as r:
            return {m["name"] for m in json.load(r)["models"]}
    except OSError:
        return None


def main(scope):
    by_provider, provider_of, tests = published()
    local = []
    if scope in ("all", "local"):
        print("== Local models (Ollama)")
        installed = installed_ollama_models()
        if installed is None:
            print("skipped: Ollama is not running on localhost:11434 (start it, or install it from ollama.com)")
        else:
            for m in by_provider["local"]:
                if m in installed or f"{m}:latest" in installed:
                    local.append(m)
                else:
                    print(f"{m} skipped: not installed (run: ollama pull {m.removesuffix(':latest')})")
            count_tokens.main(local)
    cloud_ok = []
    if scope in ("all", "cloud"):
        for provider in ("openai", "gemini", "mistral"):
            print(f"== {provider}")
            count_tokens_api.main(provider, by_provider[provider])
            try:
                count_tokens_api.counter(provider)
                cloud_ok.append(provider)
            except Exception:
                pass
        print("== claude")
        try:
            import count_tokens_claude
            count_tokens_claude.main(by_provider.get("claude") or count_tokens_claude.DEFAULT_MODELS)
        except SystemExit as e:  # the Anthropic SDK is not installed
            print(f"claude skipped: {e}")

    def specs(models):
        out = []
        for m in models:
            p = provider_of.get(m, "local")
            if p == "local" and m in local:
                out.append(m)
            elif p in cloud_ok:
                out.append(f"{p}/{m}")
        return out

    print("== Numbers & typography, casing, UPPERCASE corpus")
    s = specs(tests["numbers_typo"])
    for lot in ("local", "cloud"):
        part = [x for x in s if ("/" in x) == (lot == "cloud")]
        if part:
            numbers_typo.main(part)
    for test, module in (("case_variants", case_variants), ("case_corpus", case_corpus)):
        part = specs(tests[test])
        if part:
            module.main(part)
    print()
    compare.main()


if __name__ == "__main__":
    scope = sys.argv[1] if len(sys.argv) > 1 else "all"
    if scope not in ("all", "local", "cloud"):
        sys.exit(__doc__)
    main(scope)
