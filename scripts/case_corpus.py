"""Whole-corpus UPPERCASE test: the same 68 FR/EN pairs as count_tokens.py, converted with str.upper().
Compared with the normal-case counts in my_results/counts*.csv by analyze.py.

Usage (no prefix = local Ollama model): python case_corpus.py openai/gpt-5.5 gemini/gemini-3.8-flash qwen3.5:4b
-> my_results/case_corpus.csv (resumable)
"""
import csv, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from count_tokens import units  # noqa: E402
from numbers_typo import counter_for  # noqa: E402
from keys import Unavailable  # noqa: E402

from paths import RES  # noqa: E402
OUT = RES / "case_corpus.csv"

def main(specs):
    done = {(r["model"], r["doc"], r["unit"]) for r in csv.DictReader(OUT.open(encoding="utf-8"))} if OUT.exists() else set()
    new = not OUT.exists()
    with OUT.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["model", "doc", "unit", "type", "tok_fr_upper", "tok_en_upper"])
        for spec in specs:
            try:
                m, count, unload = counter_for(spec)
                overhead = count(".") - 1
                for doc, uid, kind, fr, en in units():
                    if (m, doc, uid) not in done:
                        w.writerow([m, doc, uid, kind, count(fr.upper()) - overhead, count(en.upper()) - overhead])
                        f.flush()
                if unload:
                    unload()
                print(m, "ok", flush=True)
            except Unavailable as e:
                print(f"{spec} skipped: {e}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
