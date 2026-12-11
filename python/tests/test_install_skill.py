from pathlib import Path
import subprocess
import sys

REPO = Path(__file__).resolve().parents[2]
LINK = Path(".agents/skills/agent-tools")


def install(*projects):
    return subprocess.run(
        [sys.executable, REPO / "install-skill.py", *projects],
        cwd=projects[0], capture_output=True, text=True,
    )


def test_selected_projects_and_repeat_install(tmp_path):
    repo = tmp_path / "a project"
    other = tmp_path / "other"
    other.mkdir()
    subprocess.run(["git", "init", "-q", repo], check=True)
    for _ in range(2):
        result = install(repo, other)
        assert result.returncode == 0, result.stderr
        for project in (repo, other):
            assert (project / LINK).samefile(REPO / "skills/agent-tools")
            guide = project / LINK / "references/agent-tool-instructions.md"
            assert guide.samefile(REPO / guide.name)
        subprocess.run(["git", "check-ignore", "-q", LINK], cwd=repo, check=True)
    assert not (tmp_path / LINK).exists()
    assert not (other / ".git").exists()


def test_conflicts_are_checked_before_install(tmp_path):
    project = tmp_path / "project"
    link = project / LINK
    link.mkdir(parents=True)
    assert install(tmp_path, project).returncode
    assert link.is_dir() and not link.is_symlink()
    link.rmdir()
    link.symlink_to("missing")
    assert install(tmp_path, project).returncode
    assert link.readlink() == Path("missing")
    assert install(tmp_path, tmp_path / "missing").returncode
    assert not (tmp_path / LINK).exists()
