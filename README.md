# Contagion Credit Risk Propagation (ML Research Prototype)

## Overview
This project models financial distress propagation across interconnected firms using lightweight machine learning.

We simulate an economic network where distress can spread via exposure links, and build predictive models to estimate systemic risk.

## Key Features
- Synthetic financial + network exposure data generator
- Baseline logistic regression model
- Improved Random Forest model with network-aware features
- Evaluation metrics (AUC, F1, Precision/Recall)
- Visualization of risk propagation
- Fully reproducible pipeline

## How to run
pip install -r requirements.txt
python experiments/run_experiment.py
