# Simulation Study: Doubly Robust Estimator (Bang & Robins, 2005)

## Project Description
This project reproduces the key simulation results from **Bang & Robins (2005)**, which introduced the *Doubly Robust (DR)* estimator for causal inference. We compare three estimators — **Outcome Regression (OR)**, **Inverse Probability Weighting (IPW)**, and **Doubly Robust (DR)** — under different model misspecification settings. The goal is to demonstrate the *double robustness* property:  
> The DR estimator remains unbiased if either the outcome model or the propensity score model is correctly specified.

## Setup Instructions
1. Clone this repository:
   ```bash
   git clone <your_repo_url>
   cd simulation-study

2. Create and activate the conda environment
    conda create -n sim-study python=3.10
    conda activate sim-study
    pip install -r requirements.txt

3. Folder structure:
    src/                 # Simulation code
    data/                # Generated data (auto-created)
    results/             # Output tables and figures
    tests/               # Unit tests
    Makefile             # Task automation

## How to Run the Complete Analysis
    To run the full simulation and generate outputs:
    make all

    This command will:

    Run all simulations
    Summarize bias, MSE, SE, and coverage
    Generate figures under results/figures/

    To clean results:
    make clean

## Summary of Key Findings:
    The Doubly Robust (DR) estimator had the smallest bias and stable MSE even when one model was misspecified.
    Results reproduce the original paper,confirming the double robustness property.
    
Author: Jun Li
Date: October 21, 2025
University of Michigan — STATS 607 Unit 2 Project
