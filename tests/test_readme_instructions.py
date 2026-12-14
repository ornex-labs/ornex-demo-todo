import pathlib
def test_readme_running_tests_section():
    readme_path = pathlib.Path('README.md')
    assert readme_path.exists()
    content = readme_path.read_text()
    assert '## Running Tests' in content
    assert 'pytest' in content
