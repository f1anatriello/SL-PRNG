# SL-PRNG — When Randomness Comes Without a Seed

Companion code for my **Bachelor's thesis in Computer Science** (Sapienza University of Rome, A.Y. 2024/25, supervisor Prof. Daniele Venturi):
*When Randomness Comes Without a Seed — Analisi e Prospettive dei PRNG seedless* ([full thesis, Italian](thesis/relazione_Anatriello_L31.pdf)).

The thesis studies **seedless pseudo-random number generators with input** (SL-PRNGs), following
*Seedless Fruit is the Sweetest* (Coretti, Dodis, Karthikeyan, Tessaro — CRYPTO 2019). A classic PRNG needs a
secret, uniformly random seed; a seedless PRNG instead starts from a public, fixed state and becomes
unpredictable only by absorbing entropy through `refresh()`. This repository implements the extractor
constructions discussed in the thesis, plus a few classic generators adapted to the same interface, and
compares them with unit tests and simple visual checks.

## What's inside

| File | Content |
|---|---|
| `extractors.py` | The three seedless constructions from the thesis, all with a 256-bit state starting at zero: **Monolithic** extractor (SHA-256 over state ‖ input), **Online** extractor (keyed BLAKE2s, absorbing input incrementally), **HKDF-style** extract-then-expand (HMAC-SHA256) |
| `prngs.py` | Classic generators wrapped in the same `refresh()` / `next(n)` interface: LCG, RC4, Xorshift — useful as non-cryptographic baselines |
| `test_prngs.py` | Unit tests run on every construction: output length, determinism without entropy, distinct consecutive outputs, effect of `refresh()` |
| `visual_test.py` | Visual checks: random-dot bitmap and noise-wave comparison between two generators |
| `run_main.py` | Demo: compares a generator that never receives entropy with one that does |
| `thesis/` | Thesis PDF |

Every generator exposes the same two operations from the PRNG-with-input model:

```python
prng.refresh(data: bytes)   # absorb new (possibly low-quality) entropy into the state
prng.next(n: int) -> bytes  # produce n pseudo-random bytes
```

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python -m unittest test_prngs -v   # 18 tests, 6 per construction
python run_main.py                 # opens the wave comparison plot
```

| Noise wave: no entropy vs. fresh entropy | Random-dot bitmap (HKDF-style, refreshed) |
|---|---|
| ![wave](docs/wave.png) | ![dots](docs/dots.png) |

## Notes

- This is an **educational** implementation meant to make the constructions concrete; it is not a vetted
  cryptographic library. For real applications use the operating system's CSPRNG (`os.urandom`, `secrets`).
- The first version was inspired by the *Coding Math* videos on building PRNGs (Middle Square, LCG,
  Mersenne Twister, RC4), which led to `prngs.py` before the extractor-based constructions.

## References

- Y. Dodis, D. Pointcheval, S. Ruhault, D. Vergnaud, D. Wichs — [*Security Analysis of Pseudo-Random Number Generators with Input: /dev/random is not Robust*](https://eprint.iacr.org/2013/338), CCS 2013
- S. Coretti, Y. Dodis, H. Karthikeyan, S. Tessaro — [*Seedless Fruit is the Sweetest: Random Number Generation, Revisited*](https://eprint.iacr.org/2019/198), CRYPTO 2019
- S. Coretti, Y. Dodis, H. Karthikeyan, N. Stephens-Davidowitz — [*On Seedless PRNGs and Premature Next*](https://eprint.iacr.org/2022/558), ITC 2022
- W. Chung, H. Kim, J. Lee, Y. Lee — [*Provable Security of Linux-DRBG in the Seedless Robustness Model*](https://eprint.iacr.org/2024/1421)
- Q. Li, H. Zhou — [*Real-Time Seedless Post-Processing for Quantum Random Number Generators*](https://arxiv.org/abs/2402.14607)
