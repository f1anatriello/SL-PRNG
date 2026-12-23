# SL-PRNG — When Randomness Comes Without a Seed

Research work and companion code for my **Bachelor's thesis in Computer Science**
(Sapienza University of Rome, A.Y. 2024/25, supervisor Prof. Daniele Venturi):
*When Randomness Comes Without a Seed — Analisi e Prospettive dei PRNG seedless*
([full thesis, Italian](thesis/relazione_Anatriello_L31.pdf)).

The thesis is a **survey**. It does not propose new results. It studies and organises recent work on
**seedless pseudo-random number generators with input** (SL-PRNGs), starting from *Seedless Fruit is the Sweetest*
(CRYPTO 2019) and *On Seedless PRNGs and Premature Next* (ITC 2022), and reworks their definitions and proofs
into a single, self-contained presentation. It was my first time working directly on cryptography papers, and it
gave me a solid grounding in provable security.

## The problem

Every classic PRNG needs a **seed**: a secret, uniformly random value. Without one, its security guarantees no longer hold.
Real systems, however, often boot with little or no entropy (embedded devices, virtual machines, fresh
installs), and an attacker who can influence or guess the seed can predict every output.

A **seedless PRNG** drops the secret seed altogether. It starts from a public, fixed state and becomes
unpredictable only by absorbing entropy from the environment through `refresh()`, then produces output with
`next()`. The question the thesis follows is: *how much security can we still prove when there is no seed at
all, and where are the limits?*

## What the thesis covers

**1. Foundations.** What an RNG is (TRNG, PRNG, CSPRNG), the properties a good one needs (unpredictability,
forward and backward security, recovery after compromise) and why traditional seeding is fragile in practice.

**2. The seedless model.**
- Entropy sources that may depend on the random oracle, and how to model them.
- **Seedless extraction**: the formal definition and three ways to build it, namely a monolithic random-oracle
  extractor, **online extractors** that absorb input block by block, and the **HKDF** extract-then-PRF paradigm.
- The formal syntax of PRNGs with input and the **robustness** security game used to analyse them.
- Concrete constructions based on **Merkle–Damgård**, **Merkle–Damgård with Davies–Meyer** and the **Sponge**
  (Keccak-style) design.
- Their security proofs, both **computational** (with the H-coefficient technique) and
  **information-theoretic**.

**3. Limits and open directions.**
- The **premature-next** problem (the generator is asked for output before it has collected enough entropy)
  and the impossibility result showing that seedless PRNGs cannot be fully robust against it in general.
- **Schedulers** as a way around that impossibility: reboot security, round-robin schedulers and smooth
  entropy assumptions.
- Where seedless ideas already appear in real systems: the **Linux DRBG** and post-processing in
  **quantum random number generators**.

**Takeaway.** Seedless constructions can be proven robust in idealised models or with independent inputs. Moving
to realistic attackers runs into structural limits, and scheduler-based designs are currently the most promising
way to recover formal guarantees.

## The code

I wrote this code for myself while working on the thesis, to **understand** how the constructions I was studying
actually behave by implementing and testing them. It is a learning aid, not a contribution of the thesis, and
**not** a cryptographic library: for real use, rely on the operating system's CSPRNG (`os.urandom`, `secrets`).

| File | Content |
|---|---|
| `extractors.py` | The three seedless constructions from the thesis, each with a 256-bit state starting at zero: **Monolithic** extractor (SHA-256 over state ‖ input), **Online** extractor (keyed BLAKE2s), **HKDF-style** extract-then-expand (HMAC-SHA256) |
| `prngs.py` | Classic generators (LCG, RC4, Xorshift) wrapped in the same interface, as non-cryptographic baselines |
| `test_prngs.py` | Unit tests shared by every construction: output length, determinism without entropy, distinct consecutive outputs, effect of `refresh()` |
| `visual_test.py` | Visual checks: random-dot bitmap and noise-wave comparison |
| `run_main.py` | Demo comparing a generator that never receives entropy with one that does |

All generators follow the PRNG-with-input interface:

```python
prng.refresh(data: bytes)   # absorb new (possibly low-quality) entropy into the state
prng.next(n: int) -> bytes  # produce n pseudo-random bytes
```

```bash
pip install -r requirements.txt
python -m unittest test_prngs -v   # unit tests
python run_main.py                 # wave comparison plot
```

| Noise wave: no entropy vs. fresh entropy | Random-dot bitmap (HKDF-style, refreshed) |
|---|---|
| ![wave](docs/wave.png) | ![dots](docs/dots.png) |

## Main references

- S. Coretti, Y. Dodis, H. Karthikeyan, S. Tessaro — [*Seedless Fruit is the Sweetest: Random Number Generation, Revisited*](https://eprint.iacr.org/2019/198), CRYPTO 2019
- S. Coretti, Y. Dodis, H. Karthikeyan, N. Stephens-Davidowitz — [*On Seedless PRNGs and Premature Next*](https://eprint.iacr.org/2022/558), ITC 2022
- Y. Dodis, D. Pointcheval, S. Ruhault, D. Vergnaud, D. Wichs — [*Security Analysis of Pseudo-Random Number Generators with Input: /dev/random is not Robust*](https://eprint.iacr.org/2013/338), CCS 2013
- W. Chung, H. Kim, J. Lee, Y. Lee — [*Provable Security of Linux-DRBG in the Seedless Robustness Model*](https://eprint.iacr.org/2024/1421)
- Q. Li, H. Zhou — [*Real-Time Seedless Post-Processing for Quantum Random Number Generators*](https://arxiv.org/abs/2402.14607)
