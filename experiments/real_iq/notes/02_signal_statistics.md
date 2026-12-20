 Initial Signal Analysis

We first inspected the MATLAB data files and confirmed their structure using h5py, since the recordings are large MATLAB v7.3/HDF5 files.

The signal variables contain two rows:

Row 0: In-phase component (I).

Row 1: Quadrature component (Q).

We then examined signal power, amplitude statistics, and spectral characteristics.

3.1 Amplitude and Power

We inspected multiple windows of 10,000 samples distributed across the recording.

Some differences were observed between the three conditions, particularly in amplitude variability.

The median amplitude standard deviation across the inspected windows was approximately:

Condition

Median amplitude standard deviation

Nojamming

0.0492

Sine

0.3426

Gaussian

0.2852

These results suggest that the amplitude distributions differ across the inspected conditions.