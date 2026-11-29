# EC2L104 – Introduction to EDA Tools
## Laboratory Exercises

**Student Name:** Sathvik  
**Roll Number:** 25EC01052  

This repository contains the Python scripts, datasets, and graphical outputs for the  laboratory exercises.


```bash
python -m pip install numpy pandas matplotlib openpyxl
```

## E1 – Setup

**Script:** `check_setup.py`

The setup script checks the Python environment and the required libraries, displays their version numbers, and generates a test plot.

Run:

```bash
python check_setup.py
```

Output:

Python : 3.14.7
numpy : 2.5.1
pandas : 3.0.5
matplotlib : 3.11.1

## E2 – First Repository

The laboratory work is maintained in a Git repository named `25EC01052`. The `.gitignore` file excludes Python cache files and files with `.log` and `.out` extensions.

The repository history can be viewed with:

```bash
git log --oneline --graph
```

## E3 – Branching

A branch named `branch_check` is used for the branching exercise. A roll-number print statement is added to `check_setup.py`, committed on the branch, and merged into `main`.

The branch and merge history can be viewed with:

```bash
git log --oneline --graph --all
```

## E4 – Merge Conflict

The merge-conflict exercise uses two branches with changes to the same axis-label line. The conflicting changes are resolved and the resolution is committed.

## E5 – GitHub

The repository is connected to GitHub. The question includes publishing the repository, cloning it into a separate local directory, committing a change in the cloned repository, pushing the change to GitHub, and pulling it into the original repository.

The repository history includes the commit `c3eba7d` (`Add date of birth`).

## E6 – Reading Data

**Script:** `E6.py`  
**Dataset:** `MOSFET_ID_VDS.xlsx`

The script loads the MOSFET ID–VDS sweep data using pandas and displays the column names, dataset dimensions, and descriptive statistics.

Run:

```bash
python E6.py
```

## E7 – Output Characteristics

**Script:** `E7.py`  
**Dataset:** `MOSFET_ID_VDS.xlsx`  
**Output:** `E7_output_characteristics.png`

The script plots the family of drain-current versus drain-source-voltage (ID–VDS) characteristics for the gate-voltage values in the dataset. The graph includes labelled axes, a legend, and a grid, and is saved at 300 DPI.

Run:

```bash
python E7.py
```

![E7 – Output Characteristics](E7_output_characteristics.png)

## E8 – Output Conductance

**Script:** `E8.py`  
**Dataset:** `MOSFET_ID_VDS.xlsx`  
**Output:** `E8_output_conductance.png`

The script calculates the output conductance (`gd`) using `numpy.gradient` and plots output conductance against drain-source voltage for the gate-voltage values in the dataset.

Run:

```bash
python E8.py
```

![E8 – Output Conductance](E8_output_conductance.png)

## E9 – Transconductance

**Script:** `E9.py`  
**Dataset:** `MOSFET_ID_VGS.csv`  
**Output:** `E9_transconductance.png`

The script calculates transconductance (`gm`) using `numpy.gradient` and plots drain current and transconductance side by side using `matplotlib.pyplot.subplots`. The peak transconductance and its corresponding gate-source voltage are marked on the graph.

Run:

```bash
python E9.py
```

![E9 – Transconductance](E9_transconductance.png)

## E10 – Threshold Voltage Extraction

**Script:** `E10.py`  
**Dataset:** `MOSFET_ID_VGS.csv`  
**Output:** `E10_threshold_voltage.png`

The script applies linear extrapolation to the ID–VGS data using `numpy.polyfit` to estimate the MOSFET threshold voltage (`VT`).

Run:

```bash
python E10.py
```

![E10 – Threshold Voltage Extraction](E10_threshold_voltage_v2.png)

## E11 – Diode Characteristics

**Script:** `E11.py`  
**Dataset:** `Diode_IV_Temperature.csv`  
**Output:** `diode_iv_temperature.png`

The script loads diode current-voltage data at different ambient temperatures and plots the I–V characteristics with labelled axes, a legend, and a grid. The graph is saved at 350 DPI.

Run:

```bash
python E11.py
```

![E11 – Diode I-V Characteristics](diode_iv_temperature.png)

## E12 – MOSFET ID–VDS Characteristics Using Equations

**Scripts:** `spice1.py`, `spice3.py`  
**Outputs:** `E12_SPICE_Level1.png`, `E12B.png`

The scripts calculate and plot the ID–VDS characteristics of the n-channel silicon MOSFET using the device parameters specified in the laboratory exercise.

- `spice1.py` implements the SPICE Level 1 model.
- `spice3.py` implements the SPICE Level 3 model.

Both scripts plot the characteristics for `VGS = 1 V`, `2 V`, and `3 V`, with `VDS` varying from `0 V` to `4 V`. The graphs include labelled axes, legends, and grids, and are saved at 350 DPI.

Run the SPICE Level 1 model:

```bash
python spice1.py
```

![E12 – SPICE Level 1](E12_SPICE_Level1.png)

Run the SPICE Level 3 model:

```bash
python spice3.py
```

![E12 – SPICE Level 3](E12B.png)

## Data Files

| Dataset | Exercise |
|---|---|
| `MOSFET_ID_VDS.xlsx` | E6, E7, E8 |
| `MOSFET_ID_VGS.csv` | E9, E10 |
| `Diode_IV_Temperature.csv` | E11 |

The datasets are stored in the repository root and are read directly by the corresponding Python scripts.


