# The French token tax

**How many more tokens does the same content cost in French than in English — on local LLMs (Ollama) and on cloud APIs?**

Measured on 9 December 2026 on 18 models: 7 local models (Ollama), 4 OpenAI, 3 Gemini, 4 Mistral models. Claude is supported by the scripts but not measured yet.

| Tokenizer generation | Models (exact IDs) | French tax |
|---|---|---:|
| Modern, large vocabulary (128k–250k) | `gpt-4o`, `gpt-5`, `gpt-5.5`, `gpt-6.2-sol`, `gemini-3.5-flash`, `gemini-3.8-flash`, `gemini-pro-latest`, `mistral-large-2512`, `mistral-medium-2604`, `mistral-small-2603`, `ministral-3b-2512`, local `qwen3.5:4b`, `ministral-3:3b`, `phi4-mini` | **+30 % to +31 %** |
| Older local models | `qwen2.5:3b` (+51 %), `llama3.2:3b` (+55 %), `mistral:7b` (+56 %), `tinyllama` (+42 %) | **+42 % to +56 %** |

- French needs **+12 % more words** for the same content; modern tokenizers then charge **+16–17 % more tokens per French word**, older ones **+27–40 %**.
- Counts are **identical across generations of the same vendor** (GPT-4o → GPT-6.2; Gemini 3.5 → Pro; all 4 Mistral API models), and two local models are exact twins of cloud tokenizers: `phi4-mini` = GPT, `ministral-3:3b` = Mistral API.
- On a 4 GB GPU with `num_ctx: 4096`, content that fits in 3,000 English tokens **overflows the context in French** on older local models (silent truncation).
- French typography inserted by Word (no-break spaces before `: ; ! ? €`) costs up to **+59 % tokens on Gemini**.
- **UPPERCASE** costs more in both languages, but more in French on modern tokenizers: on the whole corpus the French tax goes from **+30 % to +56 %** (`gpt-5.5`) and from **+31 % to +58 %** (`gemini-3.8-flash`). On old 32k vocabularies it goes *down*, because they split uppercase English just as badly.
- **Consistent with independent studies**: on every tokenizer that can be matched, these ratios sit within the values published by Serval (2026) and Petrov et al. (2023); see [the comparison](#how-these-numbers-compare-with-published-studies).

Full tables: [`results/summary.md`](results/summary.md).

## Test it yourself

**1. Install** [Python 3](https://www.python.org/downloads/) (no package needed) and, for local models, [Ollama](https://ollama.com) with at least one model of the table above, for example:

```bash
ollama pull phi4-mini
```

For cloud models, copy `.env.example` to `.env` and fill in the keys you have (OpenAI, Gemini, Mistral, Anthropic). You need neither: a missing model or key is simply skipped.

**2. Run**

```bash
git clone https://github.com/julienbrouwers/taxe-du-francais.git
cd taxe-du-francais
python scripts/run_all.py
```

(`python3` instead of `python` on macOS and Linux.) The script measures every model of the article that is available on your machine: the French tax on the 68 FR/EN pairs, then the numbers & typography, casing and UPPERCASE tests. Count a few minutes per local model on a small GPU. Token counting is free on OpenAI, Gemini and Anthropic; Mistral has no counting endpoint and costs a few cents. Add `local` or `cloud` to run one side only.

**3. Read the comparison** printed at the end — your counts next to the published ones:

```
French tax — your measurement vs the published one
Model                  Pairs      EN      FR     Tax   Published
gpt-5.5                   68   14925   19389  +29.9%   14925 EN, 19389 FR, +29.9% — 68/68 pairs: identical

Numbers & typography
  gpt-5.5               22/22 counts identical to the published ones
```

Same model, same tokenizer: the counts are identical. Your files are in `my_results/` (the published ones in `results/` are never overwritten); run `python scripts/compare.py` to see the comparison again, delete `my_results/` to start over.

**One model only** — any Ollama model, even one the article did not test:

```bash
python scripts/count_tokens.py mistral-nemo        # local (Ollama)
python scripts/count_tokens_api.py openai gpt-5.5   # cloud: openai, gemini or mistral
python scripts/compare.py
```

## Protocol

**Corpus — 68 aligned FR/EN pairs** ([`corpus/`](corpus))
- 48 segments randomly sampled (seed `2026`, 12 per stratum) from the official French and English versions of the **GDPR** (Regulation (EU) 2016/679) and the **AI Act** (Regulation (EU) 2024/1689): recitals and articles, aligned by their official IDs (`rct_N`, `art_N`). Both language versions are equally authentic, which avoids the bias of a home-made translation. Segments over 900 English words are excluded: in French they would not fit in `num_ctx` 4096, and `num_ctx` 8192 crashes `llama-server` on a 4 GB GPU.
- 20 synthetic business documents written for this experiment in both languages (emails, invoices/quotes/statements, meeting minutes, spoken transcripts, system prompts). Fictitious data.

**Counting** — each text is sent alone, with no instruction prompt around it:

| Provider | Endpoint | Cost |
|---|---|---|
| Local (Ollama 0.40.18) | `/api/generate`, `raw: true`, `num_predict: 1`, `num_ctx: 4096` → `prompt_eval_count` | free |
| OpenAI | `POST /v1/responses/input_tokens` | free |
| Google Gemini | `POST /v1beta/models/{model}:countTokens` | free |
| Anthropic | `client.messages.count_tokens` | free |
| Mistral | `POST /v1/chat/completions`, `max_tokens: 1` → `usage.prompt_tokens` | a few cents |

Per-call wrapper tokens (BOS, chat template) are measured on a one-token prompt (`"."`) and subtracted. The tax is weighted (Σ FR tokens / Σ EN tokens) with a 2,000-sample bootstrap 95 % CI.

**Hardware** — Windows 11, NVIDIA GTX 1650 Ti Max-Q (4 GB VRAM), 16 GB RAM, Python 3.14. Local models are Q4 GGUF from the Ollama library; exact digests in [`results/summary.md`](results/summary.md).

## How these numbers compare with published studies

I checked the results against the two independent studies that publish French-vs-English token ratios per tokenizer: [Serval (arXiv 2609.39001, September 2026)](https://arxiv.org/abs/2609.39001), on two corpora, and [Petrov et al. (NeurIPS 2023)](https://arxiv.org/abs/2305.15425), whose per-language counts are [published on GitHub](https://github.com/AleksandarPetrov/tokenization-fairness). Ratios below are French tokens / English tokens for the same content.

| Tokenizer | Our model(s) | This study (EU law + business) | Serval, UD PUD (Wikipedia, news) | Serval, NTREX (translated news) | Petrov, FLORES-200 |
|---|---|---:|---:|---:|---:|
| OpenAI o200k | `gpt-5.5`, `phi4-mini` | ×1.30 | ×1.30 | ×1.36 | – |
| Mistral Tekken | `mistral-large-2512`, `ministral-3:3b` | ×1.30 | ×1.24 | ×1.31 | – |
| Meta Llama 3 | `llama3.2:3b` | ×1.55 | ×1.51 | ×1.58 | – |
| Qwen2.5 / Qwen3 (same vocabulary) | `qwen2.5:3b` | ×1.51 | ×1.49 | ×1.56 | – |
| Gemma 3 (closest public relative of Gemini) | `gemini-3.8-flash` | ×1.31 | ×1.32 | ×1.41 | – |
| LLaMA SentencePiece 32k | `tinyllama` | ×1.42 | – | – | ×1.47 |
| Claude generation 5 | not measured here yet | – | ×1.42 | ×1.45 | – |

- **Every tokenizer we can match falls inside the published range**, between the two corpora of the most recent study. EU law and business documents behave like the UD sentences, and cost slightly less than translated news.
- **The gap comes from the texts, not from the counting.** Serval splits the ratio into text length and tokens per character. French is ×1.18 longer in characters on NTREX, ×1.14 on our corpus. The tokenizer part is almost identical: o200k ×1.14 here vs ×1.15, Tekken ×1.14 vs ×1.11, Llama 3 ×1.36 vs ×1.33, Qwen ×1.33 vs ×1.32.
- Mistral announced its Tekken tokenizer as ~30 % more efficient on French than its former SentencePiece tokenizer. Here `mistral:7b` (old tokenizer) needs 28 % more French tokens than `ministral-3:3b` (Tekken).
- `qwen3.5:4b` uses a new, larger vocabulary that no published study covers yet. Claude generation 5 is measured at ×1.42 to ×1.45 by Serval, above GPT, Gemini and Mistral: to be confirmed on this corpus.

## Limits

- 68 pairs: enough for tight confidence intervals on the global tax (±2.4 to ±4.2 points depending on the model), not for fine per-category claims on the 20 business documents (4 pairs per category).
- Words are counted with a whitespace split: `l'échéance` is one French word.
- Cloud tokenizers can change silently; counts are valid for the model IDs and date above.
- Local prompt speeds depend on the GPU, the driver and Ollama's version; the tax itself does not.

## Licence & sources

- Code, business corpus and measurement results: **MIT**; written content (README, summary): **CC BY 4.0** — see [`LICENSE`](LICENSE).
- EU legal texts: © European Union, https://eur-lex.europa.eu — reuse authorised provided the source is acknowledged (Commission Decision 2011/833/EU). The business corpus and all results are original to this repository.
