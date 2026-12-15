# Origami-Auto-Design-Pipeline

A scriptable, test-driven pipeline from parametric origami crease patterns to automated verification and physical validation.

**Status:** early-stage personal project, currently in Phase 1 (foundation and MVP exploration). See the [Roadmap](#roadmap).

## Overview

Origami crease patterns are easy to draw and to simulate interactively. Turning one into a verified, manufacturable structure takes several more steps: checking the pattern, simulating the fold, comparing against real paper, compensating for material thickness, and preparing files for cutting. This project explores whether those steps can be connected into one reproducible workflow written in Python, with every claim backed by automated tests and by cross-checks against independent tools.

```mermaid
flowchart LR
    A["Parameters<br/>(a, b, α, M, N)"] --> B["Crease pattern<br/>(FOLD JSON)"]
    B --> C["Automated checks<br/>(Kawasaki, Maekawa)"]
    C --> D["Cross-checks<br/>(Flat-Folder, Origami Simulator)"]
    D --> E["Physical prototype<br/>(print, fold, measure)"]
    E --> F["Compare with<br/>analytic prediction"]
    F -.-> G["Later: thick-panel conversion<br/>and fabrication output"]
```

Phase 1 covers the pipeline up to the comparison with analytic predictions, using Miura-ori as the test case. Thick-panel conversion and fabrication output belong to later phases.

## Motivation and scope

Existing tools already cover much of this space:

- [Origami Simulator](https://origamisimulator.org) simulates the folding of a crease pattern interactively in the browser, imports SVG and FOLD files, and can export the folded state.
- [Flat-Folder](https://github.com/origamimagiro/flat-folder) computes and analyzes the flat-folded states of a crease pattern, with or without a mountain-valley assignment.
- [Oriedita](https://github.com/oriedita/oriedita) is a crease pattern editor that can also show whether a pattern is flat-foldable.
- [Rabbit Ear](https://github.com/rabbit-ear/rabbit-ear) is a JavaScript library built around the FOLD format.

This project does not try to replace them. What I want to explore is how far a scripted, tested workflow can go:

1. Generate crease patterns from parameters in Python and write standard FOLD files.
2. Run automated vertex-level checks and cross-check the results against the tools above.
3. Close the loop with physical prototypes: print, fold, measure, and compare with analytic predictions.
4. Later: convert zero-thickness patterns into thick-panel structures (for example with offset-panel or hinge-shift techniques) and produce die-cut or laser-cut output.
5. Long term: apply the workflow to custom origami cushioning packaging (product model in, die-cut pattern out).

In my own workflow so far I have moved between ORIPA and Origami Simulator by hand, which is what motivated a single scripted workflow.

## Roadmap

### Phase 1: Foundation and MVP exploration (current)

Goal: build the minimum closed-loop workflow and find out which direction is worth deepening.

| Milestone | Deliverable | Status |
| --- | --- | --- |
| Research | Review of computational origami tools, thick-panel origami and origami packaging | Done |
| Tool familiarization | Miura-ori drafted in ORIPA and folded in Origami Simulator | Done |
| Project scaffolding | Engineering log, dependency list, test setup | In progress |
| MVP-1: computational geometry | Parametric Miura-ori generator that writes `.fold` files (`src/miura.py`) | Planned |
| MVP-2: automated verification | Kawasaki and Maekawa checks at every interior vertex, plus cross-checks with Flat-Folder and Origami Simulator (`src/check_vertices.py`) | Planned |
| MVP-3: physical closed loop | 1:1 printed prototype; folded dimensions (length, width, height) measured and compared with the analytic prediction | Planned |

### Phase 2: Decision and deep dive

Evaluate the three MVPs against the metrics below and lock in one direction. Candidates:

1. Scriptable verification and cross-validation tooling.
2. Thick-panel conversion.
3. Packaging structure generator.

### Phase 3: Engineering and release (co-op target)

- Refine the core algorithms of the chosen direction.
- Write API documentation and usage examples.
- Publish an engineering report with error analysis and performance tests.

## Verification approach

Each generated pattern is checked in three ways. They answer different questions, so none of them replaces the others.

| Check | What it tells me | What it does not tell me |
| --- | --- | --- |
| Local vertex conditions (own code) | At every interior vertex, alternating sector angles sum to 180 degrees (Kawasaki) and the numbers of mountain and valley creases differ by exactly 2 (Maekawa) | Both conditions are necessary but not sufficient: a pattern can pass them and still fail to fold flat globally |
| Flat-foldability analysis (Flat-Folder) | Which vertices violate local conditions, and whether valid flat-folded states exist | Nothing about the folding motion or material thickness |
| Folding simulation (Origami Simulator) | Whether the pattern folds smoothly, and how much strain the simulation needs | It is not a proof of rigid foldability: the solver is physics-based and facets can deform slightly |

Known limitations of the current approach:

- Only local conditions are implemented in this repository. Global layer ordering is left to Flat-Folder.
- Accuracy numbers from the perturbation benchmark only reflect violations that local checks can detect.
- There is no thickness model and no rigid-foldability proof yet.

## Success metrics

Engineering has to be measured with numbers. The targets below are provisional and will be revised after the first measurements.

| Direction | Metric | Target | How it is measured |
| --- | --- | --- | --- |
| 1. Computation and verification | Verification accuracy | at least 90% | Labeled set of generated valid patterns and deliberately perturbed invalid ones (`experiments/benchmark_check.py`) |
| 1. Computation and verification | Verification time | under 1 second | Miura-ori patterns from 4x4 up to 50x50 cells, timed with `time.perf_counter()` |
| 2. Thick-panel and physical experiments | Prediction error | to be set after the first measurements | Relative error between the analytic prediction and the measured folded dimensions |
| 2. Thick-panel and physical experiments | First-time assembly success rate | at least 80% | Auto-generated thick-panel structures (later phase) |
| 3. Packaging and application | Material savings | at least 20% (no baseline yet) | Comparison with traditional packaging |
| 3. Packaging and application | Folding time per package | under 1 minute (no baseline yet) | Timed assembly |

## Repository layout

```text
.
├── src/              reusable code: FOLD I/O, Miura-ori generator, vertex checks, plotting
├── tests/            pytest tests; sample FOLD files in tests/data/ (planned)
├── experiments/      one-off scripts and measurement data (benchmarks, analytic vs. measured)
├── output/           generated files: .fold files, plots, printable PDFs
├── docs/log/         engineering log: daily notes, failed attempts, conventions (planned)
├── requirements.txt  Python dependencies (planned)
└── README.md
```

## Getting started

Setup files and tests are being added during Phase 1. The commands below describe the intended workflow and work once the matching milestones are marked done.

```bash
git clone https://github.com/jmo2413/Origami-Auto-Design-Pipeline.git
cd Origami-Auto-Design-Pipeline
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest             # run from the repository root
```

## Conventions

- **File format:** FOLD (spec 1.2). `faces_vertices` are listed counterclockwise. `edges_foldAngle` is in degrees, with valley folds positive and mountain folds negative.
- **Miura-ori parameters:** parallelogram side lengths `a` and `b` in millimetres, acute angle `alpha` in degrees, and `M` rows by `N` columns of cells. Paper edges are marked `B`.
- All conventions are recorded in `docs/log/conventions.md`.

## Tech stack

| Domain | Tools | Used for |
| --- | --- | --- |
| Language | Python 3 | Core logic and scripting |
| Numerics | NumPy | Geometry and array operations |
| Plotting | Matplotlib | Crease pattern plots, printable 1:1 PDFs, error analysis |
| Testing | pytest | Unit tests and benchmarks |
| Data format | FOLD | JSON exchange format for origami models |
| Cross-checks | Origami Simulator, Flat-Folder, ORIPA, Oriedita | Folding simulation, flat-foldability analysis, pattern drafting |
| Later phases | SciPy, laser cutting, 3D printing | Non-linear solvers for fold kinematics; physical prototypes |
| Workflow | Git, GitHub | Version control and engineering log |

## Related work and references

- FOLD file format: [specification](https://edemaine.github.io/fold/doc/spec.html) and [tools](https://github.com/edemaine/fold).
- Flat-Folder: [paper (OSME 2024)](https://erikdemaine.org/papers/FlatFolder_OSME2024/paper.pdf).
- Tomohiro Tachi's [Rigid Origami Simulator and Freeform Origami](https://origami.c.u-tokyo.ac.jp/~tachi/software), free for non-commercial use under the author's terms.
- M. Schenk and S. D. Guest, "Geometry of Miura-folded metamaterials", PNAS, 2013.

## Engineering principles

As a first-year student's engineering practice project, I follow these principles:

1. **Start small.** Each milestone ends with a first working result. No premature optimization.
2. **Test before trust.** Every generator and checker has tests, and verification claims are cross-checked with independent tools.
3. **Close the loop.** Code, verification, simulation, physical fabrication, error analysis. None can be skipped.
4. **Document failures.** Every bug and failed attempt goes into `docs/log/`.
5. **Lean budget.** Paper and open-source software only in the early stages, keeping costs under a few dozen CAD.

## Contact

This is a personal engineering exploration aimed at building practical experience for future co-op applications. If you are interested in computational origami, the FOLD format or digital fabrication, feel free to reach out at [ezitown7@gmail.com](mailto:ezitown7@gmail.com).
