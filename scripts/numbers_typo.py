"""Numbers and French typography: variants of the same information.
Usage: python scripts/numbers_typo.py qwen2.5:3b openai/gpt-5.5 gemini/gemini-3.8-flash mistral/mistral-large-2512 ...
(no prefix = local Ollama model) -> my_results/numbers_typo_<lot>.csv
"""
import csv, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from count_tokens import count as ollama_count, post  # noqa: E402
from keys import Unavailable  # noqa: E402


def counter_for(spec):
    if "/" in spec:
        from count_tokens_api import counter
        provider, model = spec.split("/", 1)
        c = counter(provider)
        return model, (lambda t: c(model, t)), None
    return spec, (lambda t: ollama_count(spec, t)[0]), (lambda: post({"model": spec, "keep_alive": 0}))

NBSP, NNBSP = " ", " "  # no-break space / narrow no-break space (Word, LibreOffice)
CASES = [
    # (family, variant, text)
    ("montant", "FR espace normale", "Total TTC : 1 481 467,35 €"),
    ("montant", "FR espaces insécables (Word)", f"Total TTC{NNBSP}: 1{NNBSP}481{NNBSP}467,35{NBSP}€"),
    ("montant", "FR sans séparateur", "Total TTC : 1481467,35 €"),
    ("montant", "EN", "Total incl. VAT: €1,481,467.35"),
    ("identifiant", "SIRET groupé", "SIRET : 812 345 678 00027"),
    ("identifiant", "SIRET collé", "SIRET : 81234567800027"),
    ("identifiant", "TVA intracom", "TVA : FR45812345678"),
    ("identifiant", "IBAN", "IBAN : FR76 3000 6000 0112 3456 7890 189"),
    ("date", "FR numérique", "Échéance : 01/01/2027"),
    ("date", "FR lettres", "Échéance : 1er janvier 2027"),
    ("date", "EN lettres", "Due date: January 1, 2027"),
    ("date", "ISO", "Due date: 2027-01-01"),
    ("ponctuation", "FR typographique (Word)", f"Attention{NNBSP}! L’offre est-elle valable{NNBSP}? «{NBSP}Oui{NBSP}», répond-il{NNBSP}; c’est confirmé."),
    ("ponctuation", "FR clavier", "Attention ! L'offre est-elle valable ? \"Oui\", répond-il ; c'est confirmé."),
    ("ponctuation", "EN", "Watch out! Is the offer valid? \"Yes,\" he replies; it is confirmed."),
    ("accents", "avec accents", "Le délégué à la protection des données a précisé l'échéance réglementaire."),
    ("accents", "sans accents", "Le delegue a la protection des donnees a precise l'echeance reglementaire."),
    ("accents", "majuscules accentuées", "LE DÉLÉGUÉ À LA PROTECTION DES DONNÉES A PRÉCISÉ L'ÉCHÉANCE RÉGLEMENTAIRE."),
    ("accents", "EN", "The data protection officer specified the regulatory deadline."),
    ("chiffres", "2026", "2026"),
    ("chiffres", "123456789", "123456789"),
    ("chiffres", "3.14159265", "3.14159265"),
]

def main(specs):
    lot = "cloud" if all("/" in s for s in specs) else "local"
    from paths import RES
    OUT = RES / f"numbers_typo_{lot}.csv"
    done = {r["model"] for r in csv.DictReader(OUT.open(encoding="utf-8"))} if OUT.exists() else set()
    new = not OUT.exists()
    with OUT.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["model", "famille", "variante", "texte", "tokens"])
        for spec in specs:
            try:
                m, count, unload = counter_for(spec)
                if m in done:
                    continue
                overhead = count(".") - 1
                w.writerows([[m, fam, var, txt, count(txt) - overhead] for fam, var, txt in CASES])
                f.flush()
                if unload:
                    unload()
                print(m, "ok", flush=True)
            except Unavailable as e:
                print(f"{spec} skipped: {e}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
