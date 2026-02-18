# Solid Graphs (Stress Analysis)

This project contains two Python GUI tools for stress analysis:

- `mohr_circle.py` — plots Mohr's Circle and shows principal stresses.
- `stress_vs_theta.py` — plots normal and shear stress variation with angle \(\theta\).

## Requirements

- Python 3.9+ (recommended)
- Packages listed in `requirements.txt`

Install dependencies:

```powershell
pip install -r requirements.txt
```

If `pip` does not work directly:

```powershell
python -m pip install -r requirements.txt
```

## How to Run

From the project folder, run either script:

### 1) Mohr Circle

```powershell
python "mohr_circle.py"
```

### 2) Stress vs Theta

```powershell
python "stress_vs_theta.py"
```

## Notes

- These are Tkinter desktop GUI apps (not web apps).
- On some systems, `tkinter` may need to be installed separately with Python.
