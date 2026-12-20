## Average Mutual Information (AMI) and Delay Selection

Average Mutual Information (AMI) measures the statistical dependence between a signal's present state and its state at a later time. For our complex wireless I/Q signal, define the observation at sample \(n\) as

\[
S_n=[I[n],Q[n]]
\]

The mutual information at delay \(\tau\) is

\[
AMI(\tau)=I(S_n;S_{n+\tau})
\]

where

\[
I(X;Y)=H(X)+H(Y)-H(X,Y)
\]

Here, \(H(X)\) and \(H(Y)\) represent individual entropies, while \(H(X,Y)\) represents joint entropy. Higher mutual information indicates greater statistical dependence between the two observations.

We estimate AMI for different time delays using the KSG nearest-neighbour estimator, with \(k=5\). The first local minimum of the AMI curve is commonly used as a heuristic for selecting the time delay in time-delay embedding. It provides a reasonable compromise between redundant coordinates at small delays and weak temporal dependence at larger delays.

### Experimental Results and Selection of τ

We evaluated three interference conditions (Nojamming, Sine, and Gaussian) using four recording windows per condition. We also examined estimator settings \(k=3,5,10\).

For \(k=5\), the first local minima across the four windows were:

| Condition | First-minimum lag |
|---|---:|
| Nojamming | 5 (all windows) |
| Sine | 5 (all windows) |
| Gaussian | 4–6 |

The Gaussian condition exhibited very low estimated mutual information, making its first local minimum less stable and harder to interpret.

Based on the consistency of the Nojamming and Sine results, and the nearby minima observed for Gaussian, we selected a common delay of

\[
\boxed{\tau=5\text{ samples}}
\]

The sampling frequency is \(1\,\text{MHz}\), so this corresponds to a time delay of \(5\,\mu s\).

This is a provisional choice for subsequent delay-coordinate embedding experiments, rather than a claim that five samples is universally optimal.

Using this delay, the four-dimensional embedding is constructed as

\[
\boxed{
X_n=[I[n],Q[n],I[n+5],Q[n+5]]
}
\]

These embedded points will be used for the subsequent persistent homology analysis.