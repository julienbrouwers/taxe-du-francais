"""Same sample as count_tokens.py, counted with Claude's official `messages.count_tokens` endpoint
(free: no inference, no billed token). Results -> my_results/counts_claude.csv

Credentials: ANTHROPIC_API_KEY (environment or .env), never written in this file. Needs: pip install anthropic
Usage: python scripts/count_tokens_claude.py [model1 model2 ...]
"""
import csv, sys, pathlib

try:
    import anthropic
except ImportError:
    sys.exit("This script needs the Anthropic SDK: pip install anthropic")

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from count_tokens import units  # noqa: E402  (same sample, same seed)
from keys import candidates, Unavailable  # noqa: E402
from paths import RES  # noqa: E402

OUT = RES / "counts_claude.csv"
# Two tokenizer generations: recent (Opus 4.7 and later) vs older (4.6 / Haiku 4.5)
DEFAULT_MODELS = ["claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5", "claude-sonnet-4-6", "claude-haiku-4-5"]



client = None


def count(model, text):
    return client.messages.count_tokens(model=model, messages=[{"role": "user", "content": text}]).input_tokens


def main(models):
    global client
    try:
        client = anthropic.Anthropic(api_key=candidates("ANTHROPIC_API_KEY")[0], max_retries=8)
    except Unavailable as e:
        print(f"claude skipped: {e}", flush=True)
        return
    done = set()
    if OUT.exists():
        done = {(r["model"], r["doc"], r["unit"]) for r in csv.DictReader(OUT.open(encoding="utf-8"))}
    new = not OUT.exists()
    with OUT.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["model", "doc", "unit", "type", "words_fr", "words_en", "chars_fr", "chars_en",
                        "tok_fr", "tok_en", "sec_fr", "sec_en", "overhead"])
        for m in models:
            try:
                overhead = count(m, ".") - 1  # message wrapper (role, tags)
            except anthropic.NotFoundError:
                print(f"{m} skipped: model not available for this account", flush=True)
                continue
            except anthropic.AuthenticationError:
                print("claude skipped: ANTHROPIC_API_KEY was rejected by the API (check the key in .env)", flush=True)
                return
            for doc, uid, kind, fr, en in units():
                if (m, doc, uid) in done:
                    continue
                w.writerow([m, doc, uid, kind, len(fr.split()), len(en.split()), len(fr), len(en),
                            count(m, fr) - overhead, count(m, en) - overhead, 0, 0, overhead])
                f.flush()
            print(f"{m} done", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or DEFAULT_MODELS)
