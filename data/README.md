# Data source

`PMSM_dataset_CSV.csv` is the unmodified eight-channel CSV supplied with the coursework. It comes from Abdelkabir Bacha’s *Comprehensive Dataset for Fault Detection and Diagnosis in Inverter-Driven PMSM Systems*. The dataset record lists the [Creative Commons Attribution 4.0 International license](https://creativecommons.org/licenses/by/4.0/). The coursework code and notes have separate authorship from the dataset. [Zenodo record and citation](https://doi.org/10.5281/zenodo.14482932) · [Upstream project](https://github.com/bachaabdelkabir/PMSM-inverter-fault-diagnosis)

The CSV contains 10,892 rows and columns `Ia, Ib, VDC, IDC, T1, T2, T3, VD, FDD`. The first eight are the sensor channels used by these experiments. `F0` denotes normal operation and `F1` through `F8` denote the published fault scenarios. Refer to the upstream metadata for their physical definitions and channel calibration.
