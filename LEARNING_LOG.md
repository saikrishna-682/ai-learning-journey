## 2026-12-12 · Week 1 · First LLM API call

**Built:** Raw HTTP call to `gemini-3.5-flash-lite` using `requests` (no SDK), key loaded from `.env`.

**Numbers**
- Prompt: 8 tokens · Output: 49–67 tokens
- Latency: 0.72–0.92s across 6 runs

**Experiments**
| Settings | Result |
| --- | --- |
| default temperature | different answer each run (59 vs 49 tokens) |
| temperature 0 + seed 42 | identical 3/3 runs |
| temperature 1.0 + seed 42 | identical 3/3 runs |
| temperature 1.0, no seed | <fill in> |

**What broke**
- Wrong API key → 401 Unauthorized (HTTPError). Not retryable: fix config.
- timeout=0.01 → requests.exceptions.ConnectTimeout. Retryable: transient.

**Concepts learned**
- LLMs generate one token at a time by picking from a probability distribution.
- Temperature: 0 = always the top token (predictable); higher = more random/creative.
- Seed: fixes the random sampling, so the same seed gives the same output (best effort).
- Latency varies run to run even when output is identical (network and server load).
- Pin exact model versions; avoid `-latest` and `preview` for repeatable results.

**Interview answer (practice out loud)**
"Temperature scales the next-token probabilities: low is deterministic, high is diverse.
Seed makes sampling reproducible. For RAG I use temperature 0 so answers stay grounded
and evals are repeatable. In my first test, temp 0 + seed gave identical output 3/3 runs."

**Next:** Week 1 CLI: public API → clean CSV, with retries and tests.