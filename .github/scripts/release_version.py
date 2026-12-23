"""Set the package version in a disposable GitHub Release checkout."""

import subprocess
import sys

from packaging.version import InvalidVersion, Version


def version_from_tag(tag: str) -> str:
    """Read a canonical public Python version from a GitHub Release tag.

    Args:
        tag: Release tag with an optional single leading lowercase v.

    Returns:
        Exact version text to write into the distribution metadata.

    Raises:
        SystemExit: The tag is invalid, noncanonical or a local version.
    """
    value = tag.removeprefix("v")
    try:
        parsed = Version(value)
    except InvalidVersion:
        raise SystemExit(f"Invalid release tag: {tag!r}") from None
    if parsed.local is not None or str(parsed) != value:
        raise SystemExit(f"Use a canonical public version such as v{parsed.public}")
    return value


if __name__ == "__main__":
    version = version_from_tag(sys.argv[1])
    subprocess.run(["uv", "version", "--no-sync", version], check=True)
