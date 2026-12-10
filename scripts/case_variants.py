"""Case & accents test: the same 10 sentences in French and English, in every casing.

Variants: lower / normal / Title Case / UPPER for both languages, plus, for French only,
« no accents » and « UPPER no accents » (common in legacy ERPs, bank files, old mainframes).

Usage (no prefix = local Ollama model):
  python case_variants.py qwen2.5:3b phi4-mini openai/gpt-5.5 gemini/gemini-3.8-flash mistral/mistral-large-2512
-> my_results/case_variants.csv (appends; models already present are skipped)
"""
import csv, sys, pathlib, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from numbers_typo import counter_for  # noqa: E402
from keys import Unavailable  # noqa: E402

SENTENCES = [  # (register, FR, EN) — same content, written naturally in each language
    ("legal", "Le délégué à la protection des données a précisé l'échéance réglementaire.",
     "The data protection officer specified the regulatory deadline."),
    ("legal", "La personne concernée a le droit d'obtenir l'effacement de ses données dans les meilleurs délais.",
     "The data subject has the right to obtain the erasure of their data without undue delay."),
    ("invoice", "Facture n° 2026-1187 : maintenance trimestrielle des équipements frigorifiques, échéance à trente jours.",
     "Invoice No. 2026-1187: quarterly maintenance of refrigeration equipment, payment due within thirty days."),
    ("invoice", "Pénalités de retard exigibles dès le lendemain de la date d'échéance.",
     "Late payment penalties are due from the day after the due date."),
    ("email", "Bonjour Claire, je te confirme que la mise en production est décalée à mardi prochain.",
     "Hi Claire, I can confirm that the production release has been pushed to next Tuesday."),
    ("email", "Merci de valider le devis avant vendredi afin que nous puissions planifier l'intervention.",
     "Please approve the quote before Friday so that we can schedule the work."),
    ("minutes", "Décision : renforcer l'équipe avec un développeur supplémentaire jusqu'à fin janvier.",
     "Decision: add one more developer to the team until the end of January."),
    ("heading", "Conditions générales de vente et modalités de règlement",
     "General terms and conditions of sale and payment terms"),
    ("heading", "Article 17 — Droit à l'effacement (« droit à l'oubli »)",
     "Article 17 — Right to erasure ('right to be forgotten')"),
    ("spoken", "Alors euh, honnêtement, on n'est pas prêts côté support, faut qu'on décale.",
     "So, um, honestly, we're not ready on the support side, we need to push it back."),
]


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def variants(lang, text):
    v = {"lower": text.lower(), "normal": text, "title": text.title(), "UPPER": text.upper()}
    if lang == "FR":
        v["no accents"] = strip_accents(text)
        v["UPPER no accents"] = strip_accents(text).upper()
    return v


from paths import RES  # noqa: E402
OUT = RES / "case_variants.csv"
def main(specs):
    done = {r["model"] for r in csv.DictReader(OUT.open(encoding="utf-8"))} if OUT.exists() else set()
    new = not OUT.exists()
    with OUT.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["model", "sentence", "register", "lang", "variant", "text", "tokens"])
        for spec in specs:
            try:
                m, count, unload = counter_for(spec)
                if m in done:
                    continue
                overhead = count(".") - 1
                rows = [[m, i, reg, lang, var, t, count(t) - overhead]
                        for i, (reg, fr, en) in enumerate(SENTENCES, 1)
                        for lang, text in (("FR", fr), ("EN", en)) for var, t in variants(lang, text).items()]
                w.writerows(rows)
                f.flush()
                if unload:
                    unload()
                print(m, "ok", flush=True)
            except Unavailable as e:
                print(f"{spec} skipped: {e}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
