# ITCS-3156 Final Project

## Overview
This is the code repository for Alexander Schmid's final project for ITSC-3146: Intro to Machine Learning. 

This repository contains the following files:

* `FinalProjectWriteup.docx` - The report paper that accompanies this repo.
* `FinalProjectWriteup.pdf` - Same as above, but exported to PDF.
* `py314t-steam-project.yml` - The conda environment file for the project.
* `main-notebook.ipynb` - A Jupyter notebook containing all of the project code and displays project results.
* `main-notebook-exp1.ipynb` - An HTML export of `main-notebook.ipynb`, containing results from the first project experiment.
* `main-notebook-exp2.ipynb` - An HTML export of `main-notebook.ipynb`, containing results from the second project experiment.

## Environment

It is highly recommended that you use the provided conda environment when running `main-notebook.ipynb`.
This project uses a multi-threaded, brute-force search to find the optimal hyper-parameters for the ML models, and the
environment file specifies a free-threaded, GIL-optional version of CPython that gives a significant performance improvement.
Standard CPython with the GIL enabled can take up to three times longer to run.

To set up the environment, open an Anaconda terminal and run `conda create -f py314t-steam-project`.

## Dataset

The dataset for this project will be downloaded the first time you run `main-notebook.ipynb`.

You can also download it directly from Kaggle: [https://www.kaggle.com/datasets/nikdavis/steam-store-games](https://www.kaggle.com/datasets/nikdavis/steam-store-games)

## Misc.

Project Author: Alexander Schmid
Published on December 5th, 2026.