#!/bin/bash

# Absolute path to Anaconda
CONDA_BASE="/home/aaron/anaconda3"

# Initialise conda (GUI-safe)
source "$CONDA_BASE/etc/profile.d/conda.sh"

# Activate your environment
conda activate number-theory

# Go to this project directory
cd "$(dirname "$0")"

# Run Streamlit
streamlit run app.py
