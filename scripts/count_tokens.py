"""Count the FR and EN tokens of every pair with Ollama (prompt_eval_count) and time prompt processing.

- EU corpus: stratified random sample (fixed seed) of aligned recitals/articles, each counted alone.
- Business corpus: every pair counted alone.
Resumable: pairs already in my_results/counts.csv are skipped.
Usage: python scripts/count_tokens.py model1 [model2 ...]
"""
import csv, json, random, sys, time, pathlib, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from paths import RES  # noqa: E402
from keys import Unavailable  # noqa: E402
OUT = RES / "counts.csv"
SEED = 2026
PER_STRATUM = 12   # segments drawn per (text, type): 4 strata x 12 = 48 EU segments
MAX_WORDS = 900    # longer segments excluded: num_ctx 8192 crashes llama-server on a 4 GB GPU
NUM_CTX = 4096
URL = "http://localhost:11434/api/generate"


def post(payload):
    req = urllib.request.Request(URL, json.dumps(payload).encode("utf-8"), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=1800) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise Unavailable(f"not installed in Ollama (run: ollama pull {payload['model']})") from None
        raise
    except urllib.error.URLError:
        raise Unavailable("Ollama is not running on localhost:11434 (start Ollama, or install it from ollama.com)") from None


def count(model, text):
    d = post({"model": model, "prompt": text, "raw": True, "stream": False,
              "options": {"num_predict": 1, "num_ctx": NUM_CTX, "temperature": 0}})
    n = d["prompt_eval_count"]
    if n >= NUM_CTX - 8:
        raise RuntimeError(f"probable truncation ({n} tokens) for {model}")
    return n, d.get("prompt_eval_duration", 0) / 1e9


def load(name):
    return [json.loads(l) for l in (ROOT / "corpus" / name).open(encoding="utf-8")]


def units():
    """(doc, unit_id, type, fr, en): reproducible stratified sample of the EU corpus + the whole business corpus."""
    eu = load("eu_parallel.jsonl")
    rng = random.Random(SEED)
    for doc in ("RGPD", "AI Act"):
        for kind in ("considérant", "article"):
            pool = [r for r in eu if r["doc"] == doc and r["type"] == kind and len(r["en"].split()) <= MAX_WORDS]
            for r in sorted(rng.sample(pool, PER_STRATUM), key=lambda x: int(x["id"].split("_")[1])):
                yield doc, r["id"], kind, r["fr"], r["en"]
    for r in load("business_parallel.jsonl"):
        yield r["doc"], r["id"], r["type"], r["fr"], r["en"]


def main(models):
    OUT.parent.mkdir(exist_ok=True)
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
                overhead = count(m, ".")[0] - 1  # tokens added to every call (BOS...)
                t0 = time.time()
                for doc, uid, kind, fr, en in units():
                    if (m, doc, uid) in done:
                        continue
                    tf, sf = count(m, fr)
                    te, se = count(m, en)
                    w.writerow([m, doc, uid, kind, len(fr.split()), len(en.split()), len(fr), len(en),
                                tf - overhead, te - overhead, round(sf, 3), round(se, 3), overhead])
                    f.flush()
                post({"model": m, "keep_alive": 0})
                print(f"{m} done in {time.time() - t0:.0f} s", flush=True)
            except Unavailable as e:
                print(f"{m} skipped: {e}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
