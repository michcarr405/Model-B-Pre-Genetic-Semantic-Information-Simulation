# Model B: Pre-Genetic Semantic Information Simulation

This directory contains the core simulation code used in the study  
**“Evolution of Pre-Genetic Semantic Information in Protocells Under Variable Inheritance Fidelity”**  
(submitted to *BioSystems*).

The code implements a minimal agent-based model of protocells containing short oligomeric polymers that interact weakly with environmental metabolites and are inherited through noisy physical partitioning. The model is designed to study the emergence of *semantic information*—defined as stable statistical correlations between internal polymer features (motif identities) and locally sampled metabolite states—prior to template-based replication.

---

## Directory Structure

```
modelB_modular_pkg/
├── __init__.py
├── config.py        # Model parameters and global constants
├── core.py          # Core data structures and interaction rules
├── simulation.py   # Protocell population dynamics
├── mi.py            # Mutual information calculations
├── sweeps.py        # Inheritance-fidelity parameter sweeps
├── plotting.py     # Figure generation utilities
├── README.md        # This file
└── ../run_modelB.py # Top-level script to run simulations
```

The top-level script `run_modelB.py` (located one directory above) serves as the main entry point for running simulations and reproducing figures.

---

## Requirements

- Python ≥ 3.9  
- NumPy  
- SciPy  
- Matplotlib  

All dependencies are standard scientific Python libraries.

---

## Running the Model

From the parent directory containing `run_modelB.py`, run:

```bash
python run_modelB.py
```

This script:
- initializes model parameters defined in `config.py`,
- runs stochastic protocell simulations across inheritance-fidelity regimes,
- computes fitness and mutual information metrics,
- and generates the figures reported in the manuscript.

Key parameters controlling inheritance fidelity, interaction strengths, population size, and number of generations can be adjusted in `config.py`.

---

## Reproducibility Notes

- Each experimental condition is replicated across 20 independent simulation runs with distinct random seeds.
- Reported values correspond to means with 95% confidence intervals across replicates.
- Mutual information is computed at the population level between oligomer motif identities and locally sampled metabolite states.
- Figures produced by `plotting.py` correspond to those reported in the manuscript.

The code is provided to support transparency and reproducibility of the reported results and is not intended as a general-purpose simulation framework.

---

## License and Use

This code is provided for academic and research purposes.  
Please cite the associated manuscript if you use or adapt this model in your work.

---

## Contact

For questions regarding the code or the model, please contact:

**Michael Carr**
