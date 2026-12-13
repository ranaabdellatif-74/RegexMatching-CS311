# Direct Regular Expression Matching
Educational Python reproduction of Section 4 (Figures 4 and 6) of Christoph Walther, *Formally Verified Matching of Regular Expressions*, Journal of Automated Reasoning 70, article 18 (2026), Springer. https://doi.org/10.1007/s10817-026-09761-0

## Run
Python 3, no external dependencies.
```
python matcher.py
python -m unittest -v
```
## Method
`dagger` computes possible remaining expressions after a character; `matches` tries alternatives depth-first. Tuples represent epsilon, literal, alternation, concatenation and Kleene star. Python loops replace recursive traversal of the alternative list. The matcher does not construct a DFA or call the standard regex engine. The test suite uses `re.fullmatch` only as a reference.

## Scope
This is a Python adaptation, not the author's original VeriFun implementation. It reproduces the matching procedure only; no machine-assisted proof is reproduced. Expressions are constructed with helper functions rather than a textual parser. Recursion depth and branching limit scalability. Tests are evidence for tested inputs, not a formal correctness proof.
