import pathlib


def get_root() -> pathlib.Path:
    current_file = pathlib.Path(__file__).resolve()
    project_root = next(
        p for p in current_file.parents if (p / "pyproject.toml").is_file()
    )
    return project_root
