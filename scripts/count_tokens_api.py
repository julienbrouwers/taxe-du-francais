"""Same sample as count_tokens.py, counted with the providers' FREE token-counting endpoints (no generation):
- OpenAI: POST /v1/responses/input_tokens
- Gemini: POST /v1beta/models/{model}:countTokens
- Mistral: no counting endpoint, a 1-token completion per text (a few cents in total)
Keys are read from the environment or from .env (scripts/keys.py), never printed.
Usage: python scripts/count_tokens_api.py openai gpt-5.5 ...   |   gemini gemini-3.8-flash ...   |   mistral mistral-large-2512 ...
Results -> my_results/counts_{provider}.csv (same columns as counts.csv)
"""
import csv, json, sys, time, pathlib, urllib.request, urllib.error

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from keys import candidates, Unavailable  # noqa: E402
from count_tokens import units  # noqa: E402
from paths import RES  # noqa: E402

ROOT = pathlib.Path(__file__).parent.parent


def post(url, headers, body, tries=8):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, json.dumps(body).encode("utf-8"), {**headers, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and i < tries - 1:
                time.sleep(2 ** i)
                continue
            detail = e.read()[:160].decode("utf-8", "replace")
            if e.code in (401, 403):
                raise Unavailable(f"key rejected (HTTP {e.code})") from None
            raise Unavailable(f"HTTP {e.code}: {detail}") from None
        except urllib.error.URLError as e:
            if i < tries - 1:
                time.sleep(2 ** i)
                continue
            raise Unavailable(f"network error: {e.reason}") from None


def counter(provider):
    if provider == "openai":
        key = candidates("OPENAI_API_KEY")[0]
        return lambda m, t: post("https://api.openai.com/v1/responses/input_tokens",
                                 {"Authorization": f"Bearer {key}"}, {"model": m, "input": t})["input_tokens"]
    if provider == "gemini":
        key = candidates("GEMINI_API_KEY")[0]
        return lambda m, t: post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:countTokens",
                                 {"x-goog-api-key": key}, {"contents": [{"parts": [{"text": t}]}]})["totalTokens"]
    if provider == "mistral":
        # No counting endpoint: a minimal real request (max_tokens=1), billed (prompt + 1 output token).
        key = candidates("MISTRAL_API_KEY")[0]
        return lambda m, t: post("https://api.mistral.ai/v1/chat/completions", {"Authorization": f"Bearer {key}"},
                                 {"model": m, "max_tokens": 1, "temperature": 0,
                                  "messages": [{"role": "user", "content": t}]})["usage"]["prompt_tokens"]
    raise SystemExit(f"unknown provider: {provider} (openai, gemini or mistral)")


def main(provider, models):
    try:
        count = counter(provider)
    except Unavailable as e:
        print(f"{provider} skipped: {e}", flush=True)
        return
    out = RES / f"counts_{provider}.csv"
    done = set()
    if out.exists():
        done = {(r["model"], r["doc"], r["unit"]) for r in csv.DictReader(out.open(encoding="utf-8"))}
    new = not out.exists()
    with out.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["model", "doc", "unit", "type", "words_fr", "words_en", "chars_fr", "chars_en",
                        "tok_fr", "tok_en", "sec_fr", "sec_en", "overhead"])
        for m in models:
            try:
                overhead = count(m, ".") - 1
                for doc, uid, kind, fr, en in units():
                    if (m, doc, uid) in done:
                        continue
                    w.writerow([m, doc, uid, kind, len(fr.split()), len(en.split()), len(fr), len(en),
                                count(m, fr) - overhead, count(m, en) - overhead, 0, 0, overhead])
                    f.flush()
                print(f"{m} done (wrapper: {overhead} tokens, subtracted)", flush=True)
            except Unavailable as e:
                print(f"{m} skipped: {e}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
