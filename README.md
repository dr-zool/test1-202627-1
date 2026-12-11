# SMJE 4383 Advance Programming – Lab Test 1

**Universiti Teknologi Malaysia · Semester 1, Session 2026/2027**
**Lecturer:** AP. Ir. Dr. Zool Hilmi Ismail · **Programme:** SMJEH
**Time:** 1 hour · **Total:** 30 marks (15%)

## Instructions

- Answer **BOTH** questions **individually** within 60 minutes using your own laptop (BYOD).
- Python 3.10+ and pip must be installed before the test.
- Use only the Python standard library and pytest.
- AI coding assistants, messaging and collaboration are **prohibited** unless authorised by the examiner.
- Your repository must contain: `sensor_stats.py`, `test_sensor_stats.py`, `requirements.txt`, `setup_evidence.txt` and `debug_notes.txt`.
- Do **NOT** commit `.venv/`, `__pycache__/` or `.pytest_cache/` (already excluded by `.gitignore`).

## Getting started (do this first – 5 minutes)

1. Click **Use this template → Create a new repository**.
2. Owner: **your own account**. Repository name: **`SMJE4383_LT1_<MATRIC>`** (e.g. `SMJE4383_LT1_A23MJ0001`). Visibility: **Private**.
3. In your new repository: **Settings → Collaborators → Add people → `dr-zool`**.
4. Clone it to your laptop and work inside that folder:
   ```bash
   git clone https://github.com/<your-username>/SMJE4383_LT1_<MATRIC>.git
   cd SMJE4383_LT1_<MATRIC>
   ```
5. Commit and push regularly. **Your final push must be made before the time ends.**
   ```bash
   git add .
   git commit -m "Lab Test 1 submission"
   git push
   ```

---

## QUESTION 1 (10 marks) `[CLO3/PLO5/C5]`

**Isolated Python Programming Environment** · Suggested time: 20 minutes

A team developing a Python-based engineering monitoring application requires a reproducible project environment. Using your own laptop, complete the following tasks inside your repository folder `SMJE4383_LT1_<MATRIC>`.

**(a) [4 marks]** Create a virtual environment named `.venv` and activate it (or invoke the environment interpreter directly). Demonstrate, using a command, that the active Python executable is located inside `.venv`. Record the command and output in `setup_evidence.txt`.

**(b) [3 marks]** Install pytest inside `.venv`; verify its version; generate `requirements.txt` containing the installed dependencies. Record the commands and outputs in `setup_evidence.txt`.

**(c) [3 marks]** In `setup_evidence.txt`, state your laptop operating system and explain ONE risk of using system-wide Python packages and how a virtual environment prevents it (30–60 words).

Cross-platform command examples (choose the commands applicable to your operating system):

| OS | Create | Activate |
|---|---|---|
| Windows PowerShell | `py -m venv .venv` | `.\.venv\Scripts\Activate.ps1` |
| macOS / Linux | `python3 -m venv .venv` | `source .venv/bin/activate` |

If PowerShell execution policy prevents activation, use `.venv\Scripts\python.exe` directly. Both methods are accepted.

**Submission evidence:** `setup_evidence.txt` and `requirements.txt` (do not include the `.venv` folder).

---

## QUESTION 2 (20 marks) `[CLO1/PLO1/C4]`

**Debugging and Automated Testing of Engineering Code** · Suggested time: 40 minutes

The supplied `sensor_stats.py` file was created using an AI coding assistant and contains intentional boundary-case defects. Analyse and repair the code to meet the specifications below. Do not change the function names, parameters or return types.

- `average(values)`: return the arithmetic mean; raise `ValueError` when `values` is empty.
- `count_above(values, threshold)`: count elements **STRICTLY GREATER** than `threshold`; equal values must NOT be counted.
- `moving_average(values, window)`: return the means of **ALL** consecutive windows, including the final window. Raise `ValueError` if `window < 1` or `window > len(values)`.

**(a) [12 marks]** Correct the three functions in `sensor_stats.py`, including normal cases and the specified boundary conditions.

**(b) [6 marks]** Create `test_sensor_stats.py` containing at least FIVE meaningful pytest tests across the functions. Your tests must cover an empty input, strict threshold equality, inclusion of the final window and an invalid window. Execute `python -m pytest -q` and record the final results in `setup_evidence.txt`.

**(c) [2 marks]** In `debug_notes.txt`, explain TWO distinct defects in the original code and the corresponding corrections (70 words maximum in total).

**Example:** `moving_average([2, 4, 6, 8], 2)` must return `[3.0, 5.0, 7.0]`.

---

*END OF QUESTIONS*
