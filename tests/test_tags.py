"""Exercise tag checks and Release version selection without a remote."""

import os
import runpy
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / ".githooks/pre-push"
RELEASE_VERSION = ROOT / ".github/scripts/release_version.py"


@pytest.mark.parametrize(
    ("tag", "version"),
    [("v1.2.3", "1.2.3"), ("1.2.3", "1.2.3"), ("v1.2.3rc1", "1.2.3rc1")],
)
def test_build_version_from_tag(tmp_path, tag, version):
    """Set a different version in both the build metadata and the project lock.

    Args:
        tmp_path: Temporary checkout without network dependencies.
        tag: Published GitHub Release tag.
        version: Expected version for the Python distributions.
    """
    project = tmp_path / "pyproject.toml"
    project.write_text(
        '[project]\nname = "wecom-py"\nversion = "0.1.0"\nrequires-python = ">=3.9"\n',
        encoding="utf-8",
    )
    env = {**os.environ, "UV_OFFLINE": "1", "UV_PYTHON": sys.executable}
    subprocess.run(["uv", "lock"], cwd=tmp_path, env=env, check=True)
    subprocess.run(
        [sys.executable, str(RELEASE_VERSION), tag], cwd=tmp_path, env=env, check=True
    )
    subprocess.run(["uv", "lock", "--check"], cwd=tmp_path, env=env, check=True)
    for path in (project, tmp_path / "uv.lock"):
        assert f'version = "{version}"' in path.read_text(encoding="utf-8").splitlines()


@pytest.mark.parametrize(
    "tag",
    ["", "v", "vv1.2.3", "latest", "release/1.2.3", "1.2.3+local", "v01.2.3"],
)
def test_reject_invalid_release_tag(tag):
    """Refuse tags that cannot be published verbatim as public Python versions.

    Args:
        tag: Invalid, noncanonical or local version.
    """
    version_from_tag = runpy.run_path(str(RELEASE_VERSION))["version_from_tag"]
    with pytest.raises(SystemExit):
        version_from_tag(tag)


def test_tag_versions(tmp_path):
    """Verify multiple tags, an annotated tag, mismatches and absent metadata.

    Args:
        tmp_path: Isolated Git repository.
    """

    def git(*args):
        """Run Git only in the fixture.

        Args:
            *args: Git arguments.

        Returns:
            Command output with the trailing newline removed.
        """
        return subprocess.check_output(
            [
                "git",
                "-c",
                "user.name=Fixture",
                "-c",
                "user.email=fixture@example.invalid",
                "-c",
                "commit.gpgsign=false",
                "-c",
                "tag.gpgsign=false",
                "-c",
                "core.hooksPath=/dev/null",
                *args,
            ],
            cwd=tmp_path,
            text=True,
        ).strip()

    def run(*refs):
        """Send proposed ref updates to a hook without an interactive terminal.

        Args:
            *refs: Pairs of tag names and object IDs.

        Returns:
            Hook result including the diagnostic for a refused push.
        """
        lines = "".join(
            f"refs/tags/{tag} {oid} refs/tags/{tag} {'0' * 40}\n" for tag, oid in refs
        )
        return subprocess.run(
            [str(HOOK)],
            input=lines,
            text=True,
            capture_output=True,
            cwd=tmp_path,
            start_new_session=True,
        )

    git("init", "-q")
    git("commit", "--allow-empty", "-qm", "no project")
    empty = git("rev-parse", "HEAD")
    project = tmp_path / "pyproject.toml"
    for version in ("0.1.0", "0.2.0"):
        project.write_text(
            f'[project]\nname="wecom-py"\nversion="{version}"\n', encoding="utf-8"
        )
        git("add", "pyproject.toml")
        git("commit", "-qm", version)
        git("tag", "-a", "v" + version, "-m", version)
    first = git("rev-parse", "v0.1.0")
    second = git("rev-parse", "HEAD")
    project.write_text("invalid", encoding="utf-8")
    good = run(("v0.1.0", first), ("0.2.0", second))
    assert good.returncode == 0, good.stderr
    bad = run(("0.2.0", second), ("v0.3.0", first))
    assert bad.returncode != 0
    for info in ("v0.3.0", git("rev-parse", "v0.1.0^{commit}"), "0.1.0"):
        assert info in bad.stderr
    assert run(("v0.1.0", empty)).returncode != 0
