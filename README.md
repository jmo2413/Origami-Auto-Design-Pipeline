# Origami-Auto-Design-Pipeline
End-to-End Automated Origami Structure Design and Verification Toolchain
# 📐 Origami-Auto-Design-Pipeline

> **An end-to-end automated computational toolchain from parametric crease patterns to manufacturable physical structures.**
> *This project aims to bridge the gap in the computational origami ecosystem between "design, verification, thick-panel compensation, and digital fabrication," serving as a practical engineering exploration in computational geometry and structural engineering.*

## 🎯 Motivation & Gap Analysis

After conducting in-depth research on the current Computational Origami ecosystem, I found that while existing tools (e.g., ORIPA, Rabbit Ear, Origami Simulator) are highly mature in "description" and "simulation," there are critical engineering gaps:

1. **Lack of Global Foldability Verification**: Most existing tools rely on local verification (Kawasaki's and Maekawa's theorems). There is a lack of efficient global conflict detection and automated global foldability verifiers.
2. **Fragmented Toolchain**: Users frequently have to switch between drawing, verification, 3D simulation, CAD thick-panel compensation, and laser-cutting software. A unified workflow is missing.
3. **High Barrier for Thick-Panel Origami Automation**: Zero-thickness models fail in real-world materials. Current thick-panel compensation methods (e.g., Offset Panel, Hinge Shift) heavily rely on expert manual CAD adjustments.
4. **Gap in Customized Packaging Applications**: While commercial cushioning packaging (like honeycomb paper) is mature, there is a lack of open-source automated tools for the workflow: `Input product model -> Auto-generate custom origami cushioning structure -> Output die-cut patterns`.

**Project Goal**: To build a Minimum Viable Product (MVP) that automates the pipeline: `FOLD Generation -> Auto-Verification -> Thick-Panel Conversion -> Laser-Cutting Output`.

---

## 🗺️ Roadmap

The project adopts an agile development approach, divided into three main phases. The initial phase involves building MVPs for three different directions to verify technologies and identify personal interests, followed by a deep dive into the chosen core direction.

### Phase 1: Foundation & MVP Exploration (Current Phase)
*Goal: Master core tools, establish the minimum closed-loop workflow, and validate directions.*
- [x] **Deep Research**: Completed literature and open-source ecosystem research on computational origami, thick-panel origami, and origami packaging.
- [x] **Tool Familiarization**: Manually drafted Miura-ori in ORIPA and completed physical simulation in Origami Simulator.
- [ ] **MVP-1 (Computational Geometry)**: Parametrically generate Miura-ori using Python + NumPy and output standard `.fold` (JSON) files.
- [ ] **MVP-2 (Auto-Verification)**: Write a script to automatically traverse vertices in the FOLD file and verify local conditions (Kawasaki & Maekawa theorems).
- [ ] **MVP-3 (Physical Closed-Loop)**: Print physical prototypes, measure folding angles using mobile photography, and calculate the error between theoretical and actual values.

### Phase 2: Decision & Deep Dive (Decision Point)
*Goal: Lock in the core co-op direction based on quantitative metrics and personal interest.*
- [ ] Evaluate the completion of the three MVPs using predefined quantitative standards (see below).
- [ ] Determine the final deep-dive direction (Candidates: Global verification algorithm optimization / Thick-panel auto-converter / Packaging structure generator).

### Phase 3: Engineering & Release (Co-op Target)
*Goal: Deliver an engineering-valuable Release version and a comprehensive validation report.*
- [ ] Refine the core algorithms of the chosen direction.
- [ ] Write complete API documentation and usage examples.
- [ ] Publish the final engineering report, including error analysis and performance testing.

---

## 🛠️ Tech Stack

| Domain | Tools / Technologies | Application |
| :--- | :--- | :--- |
| **Programming** | Python 3.x | Core logic development, script automation |
| **Math & Computation**| NumPy, SciPy | Matrix operations, rotation matrices, non-linear solvers |
| **Data Visualization**| Matplotlib | Force-displacement curves, error distribution analysis |
| **Data Standard** | FOLD Format | Standard JSON data exchange format for origami models |
| **Version Control** | Git, GitHub | Code management, issue tracking, engineering log recording |
| **Digital Fabrication**| Laser Cutting / 3D Printing | Physical prototype validation |

---

## 📊 Metrics for Success

*Engineering cannot rely on feelings alone; it must be measured with numbers. The following are the quantitative acceptance criteria for each direction:*

* **Computation & Verification (Direction 1)**:
  * Auto-verification accuracy $\ge 90\%$ (compared against known foldable/unfoldable crease patterns).
  * Verification time for standard patterns $< 1$ second.
* **Thick-Panel & Physical Experiments (Direction 2)**:
  * Theoretical vs. Measured angle error $< 5^\circ$.
  * First-time assembly success rate for auto-generated thick-panel structures $\ge 80\%$.
* **Packaging & Application (Direction 3)**:
  * Material savings $\ge 20\%$ compared to traditional packaging.
  * Folding time per product package $< 1$ minute.

---

## 💡 Engineering Philosophy

As an engineering practice project for a first-year student, I adhere to the following principles:
1. **Start Small (MVP)**: The goal of each phase is simply to "get the first result running." Avoid premature optimization.
2. **Document Failures**: Record every bug and failed attempt in the `docs/log/` directory. This is the most valuable engineering experience.
3. **Closed-Loop Thinking**: Code generation -> Simulation verification -> Physical fabrication -> Error analysis. None can be missing.
4. **Lean Budget**: Use only paper and open-source software in the early stages, keeping costs under a few dozen CAD.

---

## 📬 Contact & Feedback

This is a personal engineering exploration project aimed at accumulating practical experience for future co-op applications.
If you are interested in computational origami, the FOLD format, or digital fabrication, feel free to reach out via ezitown7@gmail.com!

*"Existing tools have solved how to describe and simulate origami. I want to solve how to automatically turn origami into manufacturable engineering structures."*
