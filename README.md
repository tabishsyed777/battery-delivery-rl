# Battery-Aware Delivery RL

A delivery agent navigates a one-dimensional route, manages battery and completes a delivery.

## Environment and reward

State: position, battery and remaining steps. Actions: left, right, charge or deliver. Charging is allowed at position 2; delivery succeeds only at position 4. Each step costs 1; successful delivery earns 20. Invalid attempts are penalized, and the episode times out after 12 steps.

The environment has a deliberately small, custom Python interface: `reset(seed)` returns the state and `step(action)` returns `(state, reward, done, info)`. It is **not** a Gymnasium environment. Reset is required before stepping and after an episode ends.

## Run on macOS, Linux or Windows

1. Install Python 3.12 or later. No extra packages or paid APIs are required.
2. Open a terminal in this project's folder.
3. Run the tests: `python3 -m unittest discover -s tests -v` (on Windows use `python`).
4. Check syntax: `python3 -m compileall -q .`.
5. Train and evaluate: `python3 train.py`. Change training length with `python3 train.py --episodes 10000`.
6. Optional Docker: `docker build -t delivery-rl .` then `docker run --rm delivery-rl`.

## How learning and evaluation work

`train.py` uses tabular Q-learning, epsilon-greedy exploration, learning rate 0.15 and discount 0.95. The default is 5,000 training episodes with seed 7. Evaluation runs 100 episodes using seeds starting at 100000 and reports a random policy alongside the learned greedy policy. This is one training run, not a statistical comparison across seeds.

Observed on Python 3.12: random mean return -27.47 and success rate 9%; trained mean return 13.00 and success rate 100%. This is a deterministic toy route, so evaluation repeats the same scenario; the result is not evidence of real-world generalization.

## Project files

- `env.py`: transition and reward rules.
- `train.py`: training, random baseline and evaluation.
- `tests/test_env.py`: unit tests for environment behavior and boundaries.
- `tests/test_integration.py`: training/evaluation and reproducibility tests.
- `TEST_REPORT.md`: actual verification results and limitations.
- `.github/workflows/ci.yml`: runs checks on pushes and pull requests.
- `Dockerfile`: optional container execution.

## Limitations and next steps

This is a deterministic toy route, so evaluation repeats the same scenario; the result is not evidence of real-world generalization. The project does not use a neural network, and the action/state spaces are small. Useful extensions include Gymnasium compatibility, multiple training seeds, broader scenario distributions and stronger benchmark policies.

---

## Architecture & Repository Map

```mermaid
flowchart TD
    root["battery-delivery-rl"]
    root --> n0["tests/ (2 files): Automated tests"]
    root --> n1[".github/ (1 files): GitHub Actions workflows"]
    root --> n2["Dockerfile: Container image definition"]
    root --> n3["env.py: Python source module"]
    root --> n4["TEST_REPORT.md: Documentation"]
    root --> n5["train.py: Python source module"]
    root --> ci[".github Workflows (CI)"]
```

## Project Overview

| Attribute | Details |
| --- | --- |
| **Repository** | `battery-delivery-rl` |
| **Status** | Active repository |
| **Files (tracked scope)** | 9 |
| **Primary Languages** | Python (4) |
| **Tests** | Included |
| **CI / Workflows** | GitHub Actions |
| **License** | Not specified |

## Repository Structure

| Path | Type | Files | Purpose |
| --- | --- | ---: | --- |
| `.github/` | Directory | 1 | GitHub Actions workflows and templates |
| `tests/` | Directory | 2 | Automated test suite |
| `.gitignore` | File | 1 | Git ignore rules |
| `Dockerfile` | File | 1 | Container image definition |
| `env.py` | File | 1 | Python source module |
| `README.md` | File | 1 | Project documentation |
| `TEST_REPORT.md` | File | 1 | Documentation |
| `train.py` | File | 1 | Python source module |

## Quick Reference Commands

| Task | Command |
| --- | --- |
| **Run tests** | `pytest` or `python3 -m unittest discover -s tests` |
