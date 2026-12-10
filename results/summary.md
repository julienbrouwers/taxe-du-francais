# French token tax — results

Corpus: 68 aligned FR/EN pairs — 48 segments sampled (seed 2026) from the official FR/EN versions of the GDPR (Reg. 2016/679) and the AI Act (Reg. 2024/1689), plus 20 synthetic business documents written in both languages. Same content in both languages: French uses **+12 % words** (13,952 FR vs 12,458 EN).

Per-call wrapper tokens (BOS, chat template) are measured on a 1-token prompt and subtracted.

## 1. Exact models and FR vs EN token counts

| Provider | Exact model | Tokenizer | Counting method | EN tokens | FR tokens | FR tax | 95 % CI (bootstrap) | Median per segment |
|---|---|---|---|---:|---:|---:|---|---:|
| Local (Ollama) | `qwen2.5:3b` (`357c53fb659c`, Q4_K_M) | gpt2/qwen2, vocab 151,936 | `prompt_eval_count`, raw prompt | 15,417 | 23,320 | **+51 %** | +48 % to +56 % | +53 % |
| Local (Ollama) | `qwen3.5:4b` (`d8b0f5e9760c`, Q4_K_M) | gpt2/qwen35, vocab 248,320 | `prompt_eval_count`, raw prompt | 15,411 | 20,180 | **+31 %** | +28 % to +34 % | +32 % |
| Local (Ollama) | `llama3.2:3b` (`a80c4f17acd5`, Q4_K_M) | gpt2/llama-bpe, vocab 128,256 | `prompt_eval_count`, raw prompt | 15,012 | 23,267 | **+55 %** | +51 % to +59 % | +57 % |
| Local (Ollama) | `ministral-3:3b` (`f04aa1c738f6`, Q4_K_M) | gpt2/default, vocab 131,072 | `prompt_eval_count`, raw prompt | 15,585 | 20,307 | **+30 %** | +28 % to +33 % | +32 % |
| Local (Ollama) | `phi4-mini:latest` (`78fad5d182a7`, Q4_K_M) | gpt2/gpt-4o, vocab 200,064 | `prompt_eval_count`, raw prompt | 14,925 | 19,389 | **+30 %** | +27 % to +33 % | +30 % |
| Local (Ollama) | `tinyllama:latest` (`2644915ede35`, Q4_0) | llama/-, vocab 32,000 | `prompt_eval_count`, raw prompt | 17,618 | 24,981 | **+42 %** | +38 % to +46 % | +46 % |
| Local (Ollama) | `mistral:7b` (`6577803aa9a0`, Q4_K_M) | llama/default, vocab 32,768 | `prompt_eval_count`, raw prompt | 16,605 | 25,956 | **+56 %** | +52 % to +61 % | +57 % |
| OpenAI API | `gpt-4o` | not published | `/v1/responses/input_tokens` (free) | 14,925 | 19,389 | **+30 %** | +27 % to +33 % | +30 % |
| OpenAI API | `gpt-5` | not published | `/v1/responses/input_tokens` (free) | 14,925 | 19,389 | **+30 %** | +27 % to +33 % | +30 % |
| OpenAI API | `gpt-5.5` | not published | `/v1/responses/input_tokens` (free) | 14,925 | 19,389 | **+30 %** | +27 % to +33 % | +30 % |
| OpenAI API | `gpt-6.2-sol` | not published | `/v1/responses/input_tokens` (free) | 14,925 | 19,389 | **+30 %** | +27 % to +33 % | +30 % |
| Google Gemini API | `gemini-3.5-flash` | not published | `:countTokens` (free) | 15,383 | 20,110 | **+31 %** | +28 % to +34 % | +32 % |
| Google Gemini API | `gemini-3.8-flash` | not published | `:countTokens` (free) | 15,383 | 20,110 | **+31 %** | +28 % to +34 % | +32 % |
| Google Gemini API | `gemini-pro-latest` | not published | `:countTokens` (free) | 15,383 | 20,110 | **+31 %** | +28 % to +34 % | +32 % |
| Mistral API | `mistral-large-2512` | not published | `usage.prompt_tokens`, `max_tokens=1` | 15,585 | 20,307 | **+30 %** | +28 % to +33 % | +32 % |
| Mistral API | `mistral-medium-2604` | not published | `usage.prompt_tokens`, `max_tokens=1` | 15,585 | 20,307 | **+30 %** | +28 % to +33 % | +32 % |
| Mistral API | `mistral-small-2603` | not published | `usage.prompt_tokens`, `max_tokens=1` | 15,585 | 20,307 | **+30 %** | +28 % to +33 % | +32 % |
| Mistral API | `ministral-3b-2512` | not published | `usage.prompt_tokens`, `max_tokens=1` | 15,585 | 20,307 | **+30 %** | +28 % to +33 % | +32 % |

## 2. Decomposition: more words, or more expensive words?

| Exact model | Tokens/word EN | Tokens/word FR | « More words » effect | « Pricier words » effect | Total FR tax |
|---|---:|---:|---:|---:|---:|
| `qwen2.5:3b` | 1.24 | 1.67 | +12 % | +35 % | +51 % |
| `qwen3.5:4b` | 1.24 | 1.45 | +12 % | +17 % | +31 % |
| `llama3.2:3b` | 1.21 | 1.67 | +12 % | +38 % | +55 % |
| `ministral-3:3b` | 1.25 | 1.46 | +12 % | +16 % | +30 % |
| `phi4-mini:latest` | 1.20 | 1.39 | +12 % | +16 % | +30 % |
| `tinyllama:latest` | 1.41 | 1.79 | +12 % | +27 % | +42 % |
| `mistral:7b` | 1.33 | 1.86 | +12 % | +40 % | +56 % |
| `gpt-4o` | 1.20 | 1.39 | +12 % | +16 % | +30 % |
| `gpt-5` | 1.20 | 1.39 | +12 % | +16 % | +30 % |
| `gpt-5.5` | 1.20 | 1.39 | +12 % | +16 % | +30 % |
| `gpt-6.2-sol` | 1.20 | 1.39 | +12 % | +16 % | +30 % |
| `gemini-3.5-flash` | 1.23 | 1.44 | +12 % | +17 % | +31 % |
| `gemini-3.8-flash` | 1.23 | 1.44 | +12 % | +17 % | +31 % |
| `gemini-pro-latest` | 1.23 | 1.44 | +12 % | +17 % | +31 % |
| `mistral-large-2512` | 1.25 | 1.46 | +12 % | +16 % | +30 % |
| `mistral-medium-2604` | 1.25 | 1.46 | +12 % | +16 % | +30 % |
| `mistral-small-2603` | 1.25 | 1.46 | +12 % | +16 % | +30 % |
| `ministral-3b-2512` | 1.25 | 1.46 | +12 % | +16 % | +30 % |

## 3. By document type (EN tokens → FR tokens, tax)

| Exact model | GDPR | AI Act | Business / compte_rendu | Business / email | Business / facture | Business / oral | Business / prompt_systeme |
|---|---|---|---|---|---|---|---|
| `qwen2.5:3b` | 6,157 → 9,345 (+52 %) | 7,631 → 11,764 (+54 %) | 298 → 467 (+57 %) | 233 → 346 (+48 %) | 603 → 708 (+17 %) | 243 → 332 (+37 %) | 252 → 358 (+42 %) |
| `qwen3.5:4b` | 6,156 → 8,105 (+32 %) | 7,630 → 10,094 (+32 %) | 298 → 404 (+36 %) | 233 → 305 (+31 %) | 599 → 658 (+10 %) | 243 → 303 (+25 %) | 252 → 311 (+23 %) |
| `llama3.2:3b` | 6,033 → 9,409 (+56 %) | 7,483 → 11,756 (+57 %) | 293 → 469 (+60 %) | 228 → 344 (+51 %) | 480 → 588 (+23 %) | 243 → 334 (+37 %) | 252 → 367 (+46 %) |
| `ministral-3:3b` | 6,200 → 8,068 (+30 %) | 7,734 → 10,226 (+32 %) | 304 → 399 (+31 %) | 236 → 309 (+31 %) | 609 → 685 (+12 %) | 246 → 302 (+23 %) | 256 → 318 (+24 %) |
| `phi4-mini:latest` | 5,982 → 7,873 (+32 %) | 7,471 → 9,712 (+30 %) | 291 → 386 (+33 %) | 226 → 290 (+28 %) | 475 → 531 (+12 %) | 229 → 293 (+28 %) | 251 → 304 (+21 %) |
| `tinyllama:latest` | 6,842 → 10,023 (+46 %) | 8,944 → 12,552 (+40 %) | 341 → 508 (+49 %) | 270 → 391 (+45 %) | 661 → 736 (+11 %) | 277 → 373 (+35 %) | 283 → 398 (+41 %) |
| `mistral:7b` | 6,569 → 10,466 (+59 %) | 8,289 → 13,033 (+57 %) | 323 → 520 (+61 %) | 247 → 403 (+63 %) | 641 → 744 (+16 %) | 264 → 387 (+47 %) | 272 → 403 (+48 %) |
| `gpt-4o` | 5,982 → 7,873 (+32 %) | 7,471 → 9,712 (+30 %) | 291 → 386 (+33 %) | 226 → 290 (+28 %) | 475 → 531 (+12 %) | 229 → 293 (+28 %) | 251 → 304 (+21 %) |
| `gpt-5` | 5,982 → 7,873 (+32 %) | 7,471 → 9,712 (+30 %) | 291 → 386 (+33 %) | 226 → 290 (+28 %) | 475 → 531 (+12 %) | 229 → 293 (+28 %) | 251 → 304 (+21 %) |
| `gpt-5.5` | 5,982 → 7,873 (+32 %) | 7,471 → 9,712 (+30 %) | 291 → 386 (+33 %) | 226 → 290 (+28 %) | 475 → 531 (+12 %) | 229 → 293 (+28 %) | 251 → 304 (+21 %) |
| `gpt-6.2-sol` | 5,982 → 7,873 (+32 %) | 7,471 → 9,712 (+30 %) | 291 → 386 (+33 %) | 226 → 290 (+28 %) | 475 → 531 (+12 %) | 229 → 293 (+28 %) | 251 → 304 (+21 %) |
| `gemini-3.5-flash` | 6,060 → 8,129 (+34 %) | 7,695 → 9,993 (+30 %) | 292 → 402 (+38 %) | 233 → 302 (+30 %) | 596 → 655 (+10 %) | 257 → 317 (+23 %) | 250 → 312 (+25 %) |
| `gemini-3.8-flash` | 6,060 → 8,129 (+34 %) | 7,695 → 9,993 (+30 %) | 292 → 402 (+38 %) | 233 → 302 (+30 %) | 596 → 655 (+10 %) | 257 → 317 (+23 %) | 250 → 312 (+25 %) |
| `gemini-pro-latest` | 6,060 → 8,129 (+34 %) | 7,695 → 9,993 (+30 %) | 292 → 402 (+38 %) | 233 → 302 (+30 %) | 596 → 655 (+10 %) | 257 → 317 (+23 %) | 250 → 312 (+25 %) |
| `mistral-large-2512` | 6,200 → 8,068 (+30 %) | 7,734 → 10,226 (+32 %) | 304 → 399 (+31 %) | 236 → 309 (+31 %) | 609 → 685 (+12 %) | 246 → 302 (+23 %) | 256 → 318 (+24 %) |
| `mistral-medium-2604` | 6,200 → 8,068 (+30 %) | 7,734 → 10,226 (+32 %) | 304 → 399 (+31 %) | 236 → 309 (+31 %) | 609 → 685 (+12 %) | 246 → 302 (+23 %) | 256 → 318 (+24 %) |
| `mistral-small-2603` | 6,200 → 8,068 (+30 %) | 7,734 → 10,226 (+32 %) | 304 → 399 (+31 %) | 236 → 309 (+31 %) | 609 → 685 (+12 %) | 246 → 302 (+23 %) | 256 → 318 (+24 %) |
| `ministral-3b-2512` | 6,200 → 8,068 (+30 %) | 7,734 → 10,226 (+32 %) | 304 → 399 (+31 %) | 236 → 309 (+31 %) | 609 → 685 (+12 %) | 246 → 302 (+23 %) | 256 → 318 (+24 %) |

## 4. Local impact (GTX 1650 Ti Max-Q 4 GB, Ollama 0.40.18, `num_ctx` 4096)

Reference: content that takes 3,000 tokens in English.

| Exact model | Same content in FR | Free context left out of 4,096 (EN → FR) | Measured prompt speed | Prompt time EN → FR |
|---|---:|---|---:|---|
| `qwen2.5:3b` | 4,538 | 1,096 → **overflow (442 tokens silently truncated)** | 241 tok/s | 12 s → 19 s |
| `qwen3.5:4b` | 3,928 | 1,096 → 168 | 114 tok/s | 26 s → 34 s |
| `llama3.2:3b` | 4,650 | 1,096 → **overflow (554 tokens silently truncated)** | 214 tok/s | 14 s → 22 s |
| `ministral-3:3b` | 3,909 | 1,096 → 187 | 174 tok/s | 17 s → 22 s |
| `phi4-mini:latest` | 3,897 | 1,096 → 199 | 179 tok/s | 17 s → 22 s |
| `tinyllama:latest` | 4,254 | 1,096 → **overflow (158 tokens silently truncated)** | 280 tok/s | 11 s → 15 s |
| `mistral:7b` | 4,689 | 1,096 → **overflow (593 tokens silently truncated)** | 94 tok/s | 32 s → 50 s |

Cloud APIs bill per token: at an identical price per token, the same French content costs the « FR tax » more.

## 5. Numbers & French typography (tokens for the same information)

`⍽` = no-break space U+00A0 / narrow no-break space U+202F, inserted automatically by Word/LibreOffice in French.

| Case | Variant | Text | `qwen2.5:3b` | `qwen3.5:4b` | `llama3.2:3b` | `ministral-3:3b` | `phi4-mini:latest` | `tinyllama:latest` | `mistral:7b` | `gpt-5.5` | `gemini-3.8-flash` | `mistral-large-2512` | `ministral-3b-2512` |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| montant | FR espace normale | `Total TTC : 1 481 467,35 €` | 17 | 17 | 12 | 18 | 12 | 18 | 18 | 12 | 17 | 18 | 18 |
| montant | FR espaces insécables (Word) | `Total TTC⍽: 1⍽481⍽467,35⍽€` | 22 | 22 | 14 | 20 | 14 | 20 | 26 | 14 | 26 | 20 | 20 |
| montant | FR sans séparateur | `Total TTC : 1481467,35 €` | 15 | 15 | 10 | 16 | 10 | 16 | 16 | 10 | 15 | 16 | 16 |
| montant | EN | `Total incl. VAT: €1,481,467.35` | 18 | 18 | 13 | 18 | 13 | 19 | 19 | 13 | 18 | 18 | 18 |
| identifiant | SIRET groupé | `SIRET : 812 345 678 00027` | 22 | 22 | 13 | 21 | 13 | 22 | 21 | 13 | 21 | 21 | 21 |
| identifiant | SIRET collé | `SIRET : 81234567800027` | 19 | 19 | 10 | 18 | 10 | 19 | 18 | 10 | 18 | 18 | 18 |
| identifiant | TVA intracom | `TVA : FR45812345678` | 15 | 15 | 8 | 15 | 8 | 15 | 15 | 8 | 15 | 15 | 15 |
| identifiant | IBAN | `IBAN : FR76 3000 6000 0112 3456 7890 189` | 35 | 35 | 22 | 35 | 22 | 35 | 36 | 22 | 35 | 35 | 35 |
| date | FR numérique | `Échéance : 01/01/2027` | 15 | 15 | 11 | 15 | 11 | 15 | 15 | 11 | 15 | 15 | 15 |
| date | FR lettres | `Échéance : 1er janvier 2027` | 13 | 13 | 11 | 13 | 11 | 13 | 13 | 11 | 13 | 13 | 13 |
| date | EN lettres | `Due date: January 1, 2027` | 12 | 12 | 10 | 12 | 10 | 12 | 12 | 10 | 12 | 12 | 12 |
| date | ISO | `Due date: 2027-01-01` | 14 | 14 | 10 | 14 | 10 | 14 | 14 | 10 | 14 | 14 | 14 |
| ponctuation | FR typographique (Word) | `Attention⍽! L’offre est-elle valable⍽? «⍽Oui⍽», répond-il⍽; c’est confirmé.` | 32 | 28 | 29 | 27 | 23 | 32 | 39 | 23 | 35 | 27 | 27 |
| ponctuation | FR clavier | `Attention ! L'offre est-elle valable ? "Oui", répond-il ; c'est confirmé.` | 24 | 20 | 24 | 22 | 18 | 27 | 28 | 18 | 22 | 22 | 22 |
| ponctuation | EN | `Watch out! Is the offer valid? "Yes," he replies; it is confirmed.` | 18 | 18 | 18 | 18 | 18 | 19 | 19 | 18 | 18 | 18 | 18 |
| accents | avec accents | `Le délégué à la protection des données a précisé l'échéance réglementaire.` | 20 | 19 | 21 | 18 | 19 | 21 | 23 | 19 | 19 | 18 | 18 |
| accents | sans accents | `Le delegue a la protection des donnees a precise l'echeance reglementaire.` | 19 | 19 | 19 | 19 | 19 | 21 | 20 | 19 | 20 | 19 | 19 |
| accents | majuscules accentuées | `LE DÉLÉGUÉ À LA PROTECTION DES DONNÉES A PRÉCISÉ L'ÉCHÉANCE RÉGLEMENTAIRE.` | 35 | 33 | 35 | 36 | 34 | 38 | 37 | 34 | 31 | 36 | 36 |
| accents | EN | `The data protection officer specified the regulatory deadline.` | 9 | 9 | 9 | 9 | 9 | 11 | 9 | 9 | 9 | 9 | 9 |
| chiffres | 2026 | `2026` | 4 | 4 | 2 | 4 | 2 | 5 | 5 | 2 | 4 | 4 | 4 |
| chiffres | 123456789 | `123456789` | 9 | 9 | 3 | 9 | 3 | 10 | 10 | 3 | 9 | 9 | 9 |
| chiffres | 3.14159265 | `3.14159265` | 10 | 10 | 5 | 10 | 5 | 11 | 11 | 5 | 10 | 10 | 10 |

## 6. Casing & accents — same 10 sentences (legal, invoice, email, minutes, headings, spoken)

Total tokens over the 10 sentences. `title` = Title Case; `no accents` = accents stripped (legacy systems).

| Exact model | EN lower | EN normal | EN title | EN UPPER | FR lower | FR normal | FR title | FR UPPER | FR no accents | FR UPPER no accents | UPPER cost EN | UPPER cost FR | FR tax normal → UPPER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `qwen2.5:3b` | 162 | 159 | 164 | 219 | 227 | 226 | 268 | 339 | 222 | 298 | +38 % | +50 % | +42 % → +55 % |
| `qwen3.5:4b` | 161 | 159 | 164 | 215 | 197 | 196 | 233 | 319 | 206 | 287 | +35 % | +63 % | +23 % → +48 % |
| `llama3.2:3b` | 157 | 154 | 159 | 214 | 223 | 222 | 263 | 333 | 216 | 292 | +39 % | +50 % | +44 % → +56 % |
| `ministral-3:3b` | 165 | 161 | 174 | 274 | 199 | 200 | 243 | 367 | 203 | 327 | +70 % | +84 % | +24 % → +34 % |
| `phi4-mini:latest` | 153 | 152 | 159 | 205 | 187 | 186 | 232 | 321 | 193 | 281 | +35 % | +73 % | +22 % → +57 % |
| `tinyllama:latest` | 181 | 182 | 217 | 314 | 241 | 246 | 282 | 395 | 246 | 369 | +73 % | +61 % | +35 % → +26 % |
| `mistral:7b` | 169 | 166 | 186 | 287 | 254 | 257 | 286 | 387 | 245 | 358 | +73 % | +51 % | +55 % → +35 % |
| `gpt-5.5` | 153 | 152 | 159 | 205 | 187 | 186 | 232 | 319 | 193 | 281 | +35 % | +72 % | +22 % → +56 % |
| `gemini-3.8-flash` | 157 | 157 | 163 | 197 | 203 | 202 | 241 | 310 | 209 | 270 | +25 % | +53 % | +29 % → +57 % |
| `mistral-large-2512` | 165 | 161 | 174 | 274 | 199 | 200 | 243 | 367 | 203 | 327 | +70 % | +84 % | +24 % → +34 % |

## 7. Whole corpus in UPPERCASE (same 68 pairs, `str.upper()`)

| Exact model | EN normal → UPPER | FR normal → UPPER | FR tax, normal case | FR tax, UPPERCASE |
|---|---|---|---:|---:|
| `qwen3.5:4b` | 15,411 → 21,513 (+40 %) | 20,180 → 32,438 (+61 %) | +31 % | **+51 %** |
| `ministral-3:3b` | 15,585 → 28,170 (+81 %) | 20,307 → 39,553 (+95 %) | +30 % | **+40 %** |
| `mistral:7b` | 16,605 → 29,827 (+80 %) | 25,956 → 41,534 (+60 %) | +56 % | **+39 %** |
| `gpt-5.5` | 14,925 → 21,183 (+42 %) | 19,389 → 33,092 (+71 %) | +30 % | **+56 %** |
| `gemini-3.8-flash` | 15,383 → 20,023 (+30 %) | 20,110 → 31,658 (+57 %) | +31 % | **+58 %** |
