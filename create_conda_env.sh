#!/bin/bash
conda create -n py314t-steam -c conda-forge python=3.14 python-freethreading
conda activate py314t-steam
pip install kagglehub jupyter numpy pandas scikit-learn seaborn tqdm matplotlib