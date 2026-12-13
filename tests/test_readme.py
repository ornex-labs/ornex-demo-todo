import re
import pathlib

README_PATH = pathlib.Path(__file__).resolve().parents[1] / "README.md"


def _read_readme():
    return README_PATH.read_text(encoding="utf-8")


def _extract_code_block_after_heading(content: str, heading_regex: str) -> str:
    """Return the first fenced code block that appears after a heading matching *heading_regex*.
    If no such block exists, returns an empty string.
    """
    # Find the heading
    heading_match = re.search(heading_regex, content, re.MULTILINE)
    if not heading_match:
        return ""
    # Slice the content after the heading
    after_heading = content[heading_match.end():]
    # Find the first fenced code block (``` ... ```)
    code_match = re.search(r"```(?:[a-zA-Z]*\n)?(.*?)```", after_heading, re.DOTALL)
    return code_match.group(1).strip() if code_match else ""


def test_readme_has_running_tests_heading():
    """US-1#1: Verify that README.md contains a heading like "## Running Tests"."""
    content = _read_readme()
    assert re.search(r"^##\s+Running Tests", content, re.MULTILINE), "README is missing a '## Running Tests' heading"


def test_readme_code_block_includes_pytest_command():
    """US-1#2: Confirm the code block includes the `pytest` command."""
    content = _read_readme()
    code_block = _extract_code_block_after_heading(content, r"^##\s+Running Tests")
    assert code_block, "No code block found after the '## Running Tests' heading"
    assert "pytest" in code_block, "The code block does not contain the 'pytest' command"


def test_readme_code_block_mentions_dependency_installation():
    """US-1#3: Check that the README mentions installing dependencies with pip before running tests."""
    content = _read_readme()
    code_block = _extract_code_block_after_heading(content, r"^##\s+Running Tests")
    assert code_block, "No code block found after the '## Running Tests' heading"
    assert "pip install -r requirements.txt" in code_block, "The code block does not mention installing dependencies with 'pip install -r requirements.txt'"
