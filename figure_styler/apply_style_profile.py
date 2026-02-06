"""Apply a JSON style profile to a matplotlib figure."""

import matplotlib.pyplot as plt

from .profile_io import get_default_profile, load_profile, merge_profiles


# Mapping from MATLAB colour shorthand to matplotlib-compatible values
_COLOR_MAP = {"w": "white", "k": "black", "r": "red", "g": "green", "b": "blue"}


def _resolve_color(c):
    if isinstance(c, str):
        return _COLOR_MAP.get(c, c)
    return c


def apply_style_profile(profile="presentation", fig=None):
    """Apply a style profile to a matplotlib figure.

    Parameters
    ----------
    profile : str, Path, or dict
        A built-in alias ("presentation", "paper"), a path to a JSON file,
        or a dict of profile values.
    fig : matplotlib.figure.Figure, optional
        The target figure.  Defaults to ``plt.gcf()``.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The styled figure (for convenience / chaining).
    """
    if fig is None:
        fig = plt.gcf()

    default = get_default_profile()
    override = load_profile(profile)
    style = merge_profiles(default, override)

    _apply(fig, style)
    return fig


def _apply(fig, s):
    """Apply the merged style dict *s* to *fig*."""

    # --- Figure size ---
    if s.get("ApplyFigureSize", True):
        fig.set_size_inches(s["FigureWidthInches"], s["FigureHeightInches"])

    # --- Figure background ---
    color = s.get("FigureColor")
    if color:
        fig.set_facecolor(_resolve_color(color))

    # --- Resolve font name ---
    font = s.get("CommonFontName", "Arial")

    # --- Axes-level styling ---
    for ax in fig.get_axes():
        # Tick labels
        ax.tick_params(
            axis="both",
            labelsize=s["AxesFontSize"],
            direction=s["AxesTickDir"],
            width=s["AxesLineWidth"],
        )
        # Font on tick labels
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set_fontname(font)
            label.set_fontweight(s["AxesFontWeight"])

        # Spine width and box
        for spine in ax.spines.values():
            spine.set_linewidth(s["AxesLineWidth"])
        if s["AxesBox"] == "off":
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
        else:
            for spine in ax.spines.values():
                spine.set_visible(True)

        # X label
        ax.xaxis.label.set_fontsize(s["LabelFontSize"])
        ax.xaxis.label.set_fontweight(s["LabelFontWeight"])
        ax.xaxis.label.set_fontname(font)

        # Y label
        ax.yaxis.label.set_fontsize(s["LabelFontSize"])
        ax.yaxis.label.set_fontweight(s["LabelFontWeight"])
        ax.yaxis.label.set_fontname(font)

        # Title
        ax.title.set_fontsize(s["TitleFontSize"])
        ax.title.set_fontweight(s["TitleFontWeight"])
        ax.title.set_fontname(font)

        # Legend
        legend = ax.get_legend()
        if legend is not None:
            for text in legend.get_texts():
                text.set_fontsize(s["LegendFontSize"])
                text.set_fontweight(s["LegendFontWeight"])
                text.set_fontname(font)
            title = legend.get_title()
            if title:
                title.set_fontsize(s["LegendFontSize"])
                title.set_fontweight(s["LegendFontWeight"])
                title.set_fontname(font)

        # Colorbar (if any)
        for im in ax.images + ax.collections:
            if hasattr(im, "colorbar") and im.colorbar is not None:
                cb = im.colorbar
                cb.ax.tick_params(labelsize=s["AxesFontSize"], width=s["AxesLineWidth"])
                for label in cb.ax.get_yticklabels() + cb.ax.get_xticklabels():
                    label.set_fontname(font)
                    label.set_fontweight(s["AxesFontWeight"])
                cb.outline.set_linewidth(s["AxesLineWidth"])
                if cb.ax.yaxis.label.get_text():
                    cb.ax.yaxis.label.set_fontsize(s["LabelFontSize"])
                    cb.ax.yaxis.label.set_fontweight(s["LabelFontWeight"])
                    cb.ax.yaxis.label.set_fontname(font)

    # --- Suptitle (fig-level title) ---
    if fig._suptitle is not None:
        fig._suptitle.set_fontsize(s["SGTitleFontSize"])
        fig._suptitle.set_fontweight(s["SGTitleFontWeight"])
        fig._suptitle.set_fontname(font)

    # --- Standalone text objects added via fig.text() ---
    for txt in fig.texts:
        if txt is fig._suptitle:
            continue  # already handled
        txt.set_fontsize(s["LegendFontSize"])
        txt.set_fontweight(s["LegendFontWeight"])
        txt.set_fontname(font)

    fig.canvas.draw_idle()
