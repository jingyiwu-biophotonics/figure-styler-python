"""Safe figure export helper with overwrite protection."""

import matplotlib.pyplot as plt
from pathlib import Path


_RASTER_FORMATS = {"png", "jpg", "jpeg", "tif", "tiff"}
_VECTOR_FORMATS = {"pdf", "eps", "svg"}
_ALL_FORMATS = _RASTER_FORMATS | _VECTOR_FORMATS


def save_figure(name, fmt="png", dpi=300, fig=None, overwrite=False):
    """Save the current (or given) figure to disk.

    Parameters
    ----------
    name : str or Path
        Base filename **without** extension (e.g. ``"results_plot"``).
    fmt : str
        File format: ``"png"``, ``"jpg"``, ``"tif"``, ``"pdf"``, ``"eps"``,
        or ``"svg"``.
    dpi : int
        Resolution for raster formats.  Ignored for vector formats.
    fig : matplotlib.figure.Figure, optional
        The figure to save.  Defaults to ``plt.gcf()``.
    overwrite : bool
        If *False* (default) and the file exists, a ``_copy1`` / ``_copy2``
        suffix is appended instead of overwriting.  Set to *True* to silently
        overwrite.

    Returns
    -------
    saved_path : Path
        The path of the saved file.
    """
    if fig is None:
        fig = plt.gcf()

    fmt = fmt.lower().lstrip(".")
    if fmt not in _ALL_FORMATS:
        raise ValueError(
            f"Unsupported format {fmt!r}. Choose from: "
            + ", ".join(sorted(_ALL_FORMATS))
        )

    dest = Path(name).with_suffix(f".{fmt}")

    if dest.exists() and not overwrite:
        stem = dest.stem
        parent = dest.parent
        suffix = dest.suffix
        idx = 1
        while True:
            candidate = parent / f"{stem}_copy{idx}{suffix}"
            if not candidate.exists():
                dest = candidate
                break
            idx += 1

    kwargs = {"bbox_inches": "tight", "facecolor": fig.get_facecolor()}
    if fmt in _RASTER_FORMATS:
        kwargs["dpi"] = dpi

    fig.savefig(str(dest), format=fmt, **kwargs)
    print(f'Figure saved: "{dest}"')
    return dest
