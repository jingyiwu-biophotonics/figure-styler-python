# Python Figure Style Toolkit

A lightweight Python (matplotlib) toolkit for **consistent figure typography** across projects. This is the Python companion to [figure-styler-matlab](https://github.com/jingyiwu-biophotonics/figure-styler-matlab) — both tools share the same JSON profile format so figures look identical in MATLAB and Python.

**Features:**

- Two built-in presets: **paper** and **presentation**
- JSON-based profiles, cross-compatible with the MATLAB toolkit
- One-line API: `apply_style_profile("paper")`
- Safe export helper with overwrite protection
- Jupyter notebook demos for testing

---

## Repo contents

```
figure_styler/
  __init__.py                 — public API
  apply_style_profile.py      — apply a profile to a matplotlib figure
  save_figure.py              — export helper (raster with DPI; vector formats)
  profile_io.py               — load / save / merge JSON profiles
  profiles/
    default_profile_paper.json
    default_profile_presentation.json
notebooks/
  demo_gallery.ipynb          — gallery of test figures (mirrors MATLAB demo)
  demo_workflow.ipynb          — common workflow patterns
pyproject.toml                — pip-installable package config
requirements.txt              — dependency list (alternative install)
```

---

## Quick start

### Install

```bash
pip install -e .          # editable install from repo root
```

Or install dependencies only (without the package):

```bash
pip install -r requirements.txt
```

### Use

```python
import matplotlib.pyplot as plt
from figure_styler import apply_style_profile

plt.plot([1, 2, 3], [1, 4, 9])
plt.xlabel("x")
plt.ylabel("y")
plt.title("My Plot")

apply_style_profile("paper")    # or "presentation"
plt.tight_layout()
plt.show()
```

---

## Apply a specific profile

```python
apply_style_profile()                           # default: presentation
apply_style_profile("presentation")
apply_style_profile("paper")
apply_style_profile("my_custom_profile.json")   # custom JSON path
apply_style_profile({"CommonFontName": "Verdana", "TitleFontSize": 15})  # inline dict
```

You can also pass a specific figure:

```python
fig, ax = plt.subplots()
ax.plot(x, y)
apply_style_profile("paper", fig=fig)
```

---

## Export figures

```python
from figure_styler import save_figure

save_figure("my_figure", "png", dpi=300)   # raster with DPI
save_figure("my_figure", "pdf")            # vector format
save_figure("my_figure", "svg", fig=fig)   # specific figure
```

Supported formats: `png`, `jpg`, `tif`, `pdf`, `eps`, `svg`.

If the file already exists, a `_copy1` suffix is appended automatically (pass `overwrite=True` to replace).

---

## Create and reuse custom profiles

```python
from figure_styler import load_profile, save_profile

# Start from a built-in preset
my_style = load_profile("paper")

# Tweak
my_style["CommonFontName"] = "Times New Roman"
my_style["TitleFontSize"] = 13
my_style["AxesBox"] = "on"

# Save for reuse
save_profile(my_style, "my_lab_style.json")

# Later, apply from file
apply_style_profile("my_lab_style.json")
```

---

## Demo notebooks

```bash
cd notebooks
jupyter notebook demo_gallery.ipynb     # test all chart types
jupyter notebook demo_workflow.ipynb    # workflow patterns
```

---

## Cross-tool consistency (MATLAB + Python)

Both toolkits read the **same JSON profile format**. To share a profile:

```python
# Python
apply_style_profile("../figure-styler-matlab/default_profile_paper.json")
```

```matlab
% MATLAB
apply_font_profile('default_profile_paper.json')
```

---

## MATLAB ↔ Python API mapping

| MATLAB | Python |
|--------|--------|
| `apply_font_profile('paper')` | `apply_style_profile("paper")` |
| `apply_font_profile('my.json')` | `apply_style_profile("my.json")` |
| `save_figure('fig1', 'pdf')` | `save_figure("fig1", "pdf")` |
| `style_profile_load('my.json')` | `load_profile("my.json")` |
| `style_profile_save(s, 'my.json')` | `save_profile(s, "my.json")` |
| `figure_gallery_demo('paper')` | `notebooks/demo_gallery.ipynb` |
| `style_panel()` | Edit profile dict in notebook |

---

## Default profiles

- **`default_profile_paper.json`** — Compact fonts (9–11 pt), 6.75 × 4.25 in. For manuscripts.
- **`default_profile_presentation.json`** — Larger fonts (14–18 pt), 10 × 5.6 in. For slides.

---

## Contact

- Jingyi Wu — jingyiwu@andrew.cmu.edu

---

## License

Released under the MIT License. See `LICENSE`.
