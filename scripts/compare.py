"""Compare your measurements (my_results/) with the published ones (results/).

1. French tax: English and French tokens per model, and how many of the 68 pairs give
   exactly the published count. A model absent from the published results shows its own tax.
2. Other tests (numbers & typography, casing, corpus in UPPERCASE): identical counts or not.
Usage: python scripts/compare.py
"""
import csv, sys, pathlib
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from paths import RES, REFERENCE  # noqa: E402


def name(m):
    return m.removesuffix(":latest")


def rows(folder, pattern):
    return [r for p in sorted(folder.glob(pattern)) for r in csv.DictReader(p.open(encoding="utf-8"))]


def counts(folder):
    data = defaultdict(dict)
    for r in rows(folder, "counts*.csv"):
        data[name(r["model"])][(r["doc"], r["unit"])] = (int(r["tok_fr"]), int(r["tok_en"]))
    return data


def keyed(folder, pattern, key, value):
    data = defaultdict(dict)
    for r in rows(folder, pattern):
        data[name(r["model"])][tuple(r[k] for k in key)] = tuple(r[v] for v in value)
    return data


OTHER_TESTS = [  # label, files, key columns, value columns
    ("Numbers & typography", "numbers_typo_*.csv", ("famille", "variante"), ("tokens",)),
    ("Casing (10 sentences)", "case_variants.csv", ("sentence", "lang", "variant"), ("tokens",)),
    ("Corpus in UPPERCASE", "case_corpus.csv", ("doc", "unit"), ("tok_fr_upper", "tok_en_upper")),
]


def tax(pairs):
    fr = sum(v[0] for v in pairs.values()); en = sum(v[1] for v in pairs.values())
    return en, fr, (fr / en - 1) * 100 if en else 0


def main():
    if RES == REFERENCE:
        sys.exit("RESULTS_DIR=results: nothing to compare (this is the reference folder).")
    mine, ref = counts(RES), counts(REFERENCE)
    others = [(label, keyed(RES, pat, k, v), keyed(REFERENCE, pat, k, v)) for label, pat, k, v in OTHER_TESTS]
    if not mine and not any(m for _, m, _ in others):
        sys.exit(f"Nothing measured in {RES.name}/ yet: install an Ollama model (ollama pull phi4-mini) "
                 "or add an API key to .env, then run again.")
    if mine:
        print("French tax — your measurement vs the published one")
        print(f"{'Model':<22}{'Pairs':>6}{'EN':>8}{'FR':>8}{'Tax':>8}   Published")
        for m, pairs in sorted(mine.items()):
            en, fr, t = tax(pairs)
            line = f"{m:<22}{len(pairs):>6}{en:>8}{fr:>8}{t:>+7.1f}%"
            if m in ref:
                same = sum(ref[m].get(k) == v for k, v in pairs.items())
                ren, rfr, rt = tax({k: ref[m][k] for k in pairs if k in ref[m]})
                ok = "identical" if same == len(pairs) else f"{len(pairs) - same} pair(s) differ"
                line += f"   {ren} EN, {rfr} FR, {rt:+.1f}% — {same}/{len(pairs)} pairs: {ok}"
            else:
                line += "   (not in the published results: new model)"
            print(line)
    for label, m_data, r_data in others:
        if not m_data:
            continue
        print(f"\n{label}")
        for m, vals in sorted(m_data.items()):
            if m not in r_data:
                print(f"  {m:<22}{len(vals)} counts (not in the published results)")
                continue
            same = sum(r_data[m].get(k) == v for k, v in vals.items())
            diff = "" if same == len(vals) else f" — {len(vals) - same} differ"
            print(f"  {m:<22}{same}/{len(vals)} counts identical to the published ones{diff}")


if __name__ == "__main__":
    main()
