# Delay-Coordinate Embedding

## Motivation

After selecting a delay of $\tau = 5$ samples from the AMI analysis, we construct a delay-coordinate embedding of the complex I/Q signal. The goal is to represent the temporal evolution of the signal as a point cloud in $\mathbb{R}^4$, which can then be used for persistent homology analysis.

## Signal Representation

For each recording condition, we extract a contiguous window of $N = 10{,}000$ samples starting at offset $20{,}000{,}000$ from the dataset `w27.mat`. Let $I[n]$ and $Q[n]$ denote the in-phase and quadrature components at sample index $n$. We form the complex-valued signal

$$
z[n] = I[n] + j Q[n], \qquad n = 0, 1, \ldots, N-1.
$$

## Delay-Coordinate Embedding

Using the selected delay $\tau = 5$, we define the embedding map

$$
\Phi : n \mapsto X_n \in \mathbb{R}^4
$$

by

$$
X_n = \bigl(I[n],\; Q[n],\; I[n+\tau],\; Q[n+\tau]\bigr), \qquad n = 0, 1, \ldots, N-\tau-1.
$$

This produces a point cloud

$$
\mathcal{X} = \{X_n\}_{n=0}^{N-\tau-1} \subset \mathbb{R}^4
$$

with $N - \tau = 9{,}995$ points.

## Experimental Settings

| Parameter | Value |
|---|---:|
| Dataset | `w27.mat` |
| Conditions | Nojamming, Sine, Gaussian |
| Offset | $20{,}000{,}000$ samples |
| Window size ($N$) | $10{,}000$ samples |
| Delay ($\tau$) | $5$ samples |
| Sampling frequency | $1\,\mathrm{MHz}$ |
| Time delay | $5\,\mu\mathrm{s}$ |
| Embedding dimension | $4$ |

## Implementation

The embedding is implemented in `scripts/delay_embedding.py`. For each condition, the script:

1. Loads the $I$ and $Q$ components from the selected window.
2. Constructs the complex signal $z[n] = I[n] + jQ[n]$.
3. Builds the $\mathbb{R}^4$ point cloud using the delay-coordinate map.
4. Saves the point cloud and metadata as a compressed NumPy archive (`.npz`) in `results/point_clouds/`.

## Visualization

![Nojamming delay embedding projections](../results/figures/Nojamming_embedding.png)

![Sine delay embedding projections](../results/figures/Sine_embedding.png)

![Gaussian delay embedding projections](../results/figures/Gaussian_embedding.png)

*2D projections of the 4D delay embedding ($\tau=5$) illustrate how the I/Q trajectory geometry differs across the Nojamming, Sine, and Gaussian interference conditions.*

## Output

Each output file stores the embedded point cloud together with the experiment parameters (`tau`, `offset`, `window_size`, and `condition`). These point clouds are the inputs for the subsequent persistent homology computation.
