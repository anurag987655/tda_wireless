# TDA for Wireless Signal Analysis

This project explores the use of Topological Data Analysis (TDA), particularly persistent homology, to study wireless signals under different interference conditions.

## Research Question

**Can persistent homology help us distinguish between different wireless interference conditions, and does it provide information beyond conventional signal-processing methods?**

## About the Project

Wireless devices receive signals that can be affected by different types of interference. Usually, we study these signals using features such as power, frequency, and statistical measurements.

In this project, I am exploring another approach: studying the shape and structure of wireless signals using topology.

The goal is to understand whether these topological features can reveal useful information about the signals.

## What I've Done So Far

The work so far includes:

1. **Dataset exploration:** Inspected real wireless I/Q measurements under three conditions: no jamming, sine-wave jamming, and Gaussian-noise jamming.
2. **Signal analysis:** Examined signal power, frequency characteristics, and autocorrelation.
3. **Mutual information:** Studied the relationship between signal samples at different time delays to select a suitable delay for embedding.
4. **Delay embedding:** Converted the I/Q signals into four-dimensional point clouds using a delay of five samples.
5. **Persistent homology:** Applied Vietoris–Rips filtrations to study connected components and loops in the point clouds.
6. **Initial comparisons:** Compared the persistence results across the three conditions using raw and standardized coordinates.
7. **Stability testing:** Repeated the experiments with five different random samples to see how much the results change.

These are preliminary experiments using one recording. Further analysis is needed to determine whether the observed differences are consistent across other recordings.

## Project Structure

```text
tda_wireless/
│
├── dataset/                 # Dataset inspection and analysis
│
├── experiments/
│   └── real_iq/
│       ├── scripts/         # Signal analysis scripts
│       ├── results/         # Analysis results
│       ├── notes/           # Research notes
│       ├── delay_embedding/ # Delay-coordinate embedding
│       └── persistent_homology/
│                            # Persistent homology experiments
│
├── bpsk/                    # BPSK experiments
├── qpsk/                    # QPSK experiments
├── signals/                 # Signal-related experiments
└── paper/                   # Research papers and references
```

## Current Direction

The next step is to test whether the topological features remain consistent with larger point clouds and across different recordings.

Eventually, I plan to compare conventional signal-processing features with topological features to understand whether combining the two approaches provides any benefit.
