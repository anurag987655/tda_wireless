# Dataset

We use the real-world wireless dataset:

A Dataset of Physical-Layer Measurements in Indoor Wireless Jamming Scenarios (2022).

The dataset contains complex baseband I/Q measurements collected using software-defined radios.

The three signal conditions currently under investigation are:

Nojamming: Legitimate transmission without an intentional jammer.

Sine: Legitimate transmission with a sine-wave jammer.

Gaussian: Legitimate transmission with a Gaussian-noise jammer.

The recordings contain separate in-phase (I) and quadrature (Q) components.

The complex-valued received signal is represented as:

[
z[n]=I[n]+jQ[n]
]

The sampling rate is:

[
f_s=1\text{ MHz}
]

One sample therefore corresponds to one microsecond.