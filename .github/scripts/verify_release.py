"""Verify a WeCom source distribution and wheel before publication on Python 3.11+."""

import sys
import tarfile
from email.parser import BytesParser
from pathlib import Path
from zipfile import ZipFile

import tomllib
from packaging.requirements import Requirement
from release_version import version_from_tag


def verify(tag: str) -> None:
    """Validate both distributions against a release tag and the source tree.

    Args:
        tag: Release ref without refs/tags/, optionally prefixed by v.

    Raises:
        SystemExit: A name, version, dependency or archive contents check failed.
    """
    project = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))[
        "project"
    ]
    name, version = project["name"], project["version"]
    if version_from_tag(tag) != version or name != "wecom-py":
        raise SystemExit(f"Unexpected tag or project: {tag}, {name} {version}")
    lock = tomllib.loads(Path("uv.lock").read_text(encoding="utf-8"))
    locked = [pkg["version"] for pkg in lock["package"] if pkg["name"] == name]
    if locked != [version]:
        raise SystemExit(f"uv.lock does not match {name} {version}")
    (wheel,) = Path("dist").glob("*.whl")
    (source,) = Path("dist").glob("*.tar.gz")
    stem = f"wecom_py-{version}"
    if wheel.name != f"{stem}-py3-none-any.whl" or source.name != f"{stem}.tar.gz":
        raise SystemExit("Archive names do not match the project version")
    package = Path("src/wecom_py")
    expected = {p.relative_to("src").as_posix() for p in package.rglob("*.py")} | {
        "wecom_py/py.typed"
    }
    with ZipFile(wheel) as archive:
        (info,) = [p for p in archive.namelist() if p.endswith(".dist-info/METADATA")]
        metadata = archive.read(info)
        prefix = info.split("/")[0] + "/"
        installed = {p for p in archive.namelist() if not p.startswith(prefix)}
        if (
            installed != expected
            or prefix != f"{stem}.dist-info/"
            or prefix + "licenses/LICENSE" not in archive.namelist()
        ):
            raise SystemExit(f"Wheel files differ: {installed ^ expected}")
        for path in expected:
            if archive.read(path) != (Path("src") / path).read_bytes():
                raise SystemExit(f"Stale wheel file: {path}")
    with tarfile.open(source) as archive:
        (info,) = [p for p in archive.getnames() if p.split("/")[1:] == ["PKG-INFO"]]
        source_metadata = archive.extractfile(info).read()
        files = set()
        for entry in archive:
            if entry.isdir():
                continue
            root, _, relative = entry.name.partition("/")
            if root != stem or not entry.isfile() or relative in files:
                raise SystemExit(f"Invalid sdist file: {entry.name}")
            files.add(relative)
        required = {
            "LICENSE",
            "pyproject.toml",
            "README.md",
            "uv.lock",
            "MANIFEST.in",
            ".python-version",
            "API.md",
            ".githooks/pre-push",
        }
        for folder, patterns in {
            "tools": ("*.py",),
            "tests": ("*.py", "*.jsonl"),
            "examples": ("*.py",),
            ".github/scripts": ("*.py",),
        }.items():
            for pattern in patterns:
                required.update(p.as_posix() for p in Path(folder).rglob(pattern))
        required.update("src/" + p for p in expected)
        generated = {"PKG-INFO", "setup.cfg"} | {
            f"src/wecom_py.egg-info/{item}"
            for item in (
                "PKG-INFO",
                "SOURCES.txt",
                "dependency_links.txt",
                "requires.txt",
                "top_level.txt",
            )
        }
        if files - generated != required:
            raise SystemExit(
                f"Unexpected sdist contents: {(files - generated) ^ required}"
            )
        for path in required:
            if archive.extractfile(f"{stem}/{path}").read() != Path(path).read_bytes():
                raise SystemExit(f"Stale sdist file: {path}")
    for path, raw in ((source, source_metadata), (wheel, metadata)):
        record = BytesParser().parsebytes(raw, headersonly=True)
        if (
            record["Name"] != name
            or record["Version"] != version
            or record["Requires-Python"] != project["requires-python"]
        ):
            raise SystemExit(f"Incorrect project metadata in {path}")
        actual = record.get_all("Requires-Dist", [])
        if {Requirement(s) for s in actual} != {
            Requirement(s) for s in project["dependencies"]
        }:
            raise SystemExit(f"Unexpected dependencies in {path}: {actual}")


if __name__ == "__main__":
    verify(sys.argv[1])
