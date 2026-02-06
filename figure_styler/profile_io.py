"""Load and save JSON style profiles."""

import json
from pathlib import Path

_PROFILES_DIR = Path(__file__).resolve().parent / "profiles"

_BUILTIN_ALIASES = {
    "presentation": _PROFILES_DIR / "default_profile_presentation.json",
    "paper": _PROFILES_DIR / "default_profile_paper.json",
}

_DEFAULT_PROFILE_PATH = _BUILTIN_ALIASES["presentation"]


def resolve_profile_path(profile):
    """Resolve a profile name, alias, or path to an absolute Path.

    Resolution order:
      1. Built-in alias ("presentation" or "paper")
      2. Existing file path (absolute or relative to cwd)
      3. File inside the built-in profiles directory
    """
    if isinstance(profile, dict):
        return profile  # already a dict, used directly

    name = str(profile).strip()
    key = name.lower()

    # 1. Built-in alias
    if key in _BUILTIN_ALIASES:
        return _BUILTIN_ALIASES[key]

    # Ensure .json extension
    p = Path(name)
    if p.suffix == "":
        p = p.with_suffix(".json")

    # 2. Existing file (absolute or relative to cwd)
    if p.is_file():
        return p.resolve()

    # 3. Inside the profiles directory
    candidate = _PROFILES_DIR / p.name
    if candidate.is_file():
        return candidate.resolve()

    raise FileNotFoundError(f"Profile not found: {name}")


def load_profile(profile="presentation"):
    """Load a style profile and return it as a dict.

    Parameters
    ----------
    profile : str or Path or dict
        A built-in alias ("presentation", "paper"), a path to a JSON file,
        or a dict that is returned as-is.
    """
    if isinstance(profile, dict):
        return dict(profile)

    path = resolve_profile_path(profile)
    with open(path, "r") as f:
        return json.load(f)


def save_profile(profile_dict, path):
    """Save a profile dict to a JSON file.

    Parameters
    ----------
    profile_dict : dict
        The profile data.
    path : str or Path
        Destination path.  A ``.json`` extension is appended if missing.
    """
    p = Path(path)
    if p.suffix == "":
        p = p.with_suffix(".json")
    with open(p, "w") as f:
        json.dump(profile_dict, f, indent=2)
        f.write("\n")


def get_default_profile():
    """Return the default profile dict (presentation)."""
    return load_profile(_DEFAULT_PROFILE_PATH)


def merge_profiles(default, override):
    """Merge *override* into *default*, returning a new dict.

    Only keys present in *default* are carried forward; extra keys in
    *override* are ignored (matching the MATLAB behaviour).
    """
    merged = dict(default)
    for key in default:
        if key in override:
            merged[key] = override[key]
    return merged
