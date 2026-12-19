"""Read the bundled sample corpus and local Python samples."""

import gzip
from pathlib import Path


def sample_path(path: Path) -> Path:
    if not path.exists():
        archived = path.with_suffix(".py.gz")
        if archived.exists():
            return archived
    return path


def sample_paths(folder: Path) -> list[Path]:
    paths = set(folder.glob("*.py"))
    paths.update(archive.with_suffix("") for archive in folder.glob("*.py.gz"))
    return sorted(paths)


def read_sample(path: Path) -> str:
    path = sample_path(path)
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as handle:
        return handle.read()


def write_sample_text(path: Path, source: str) -> None:
    path = sample_path(path)
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "wt", encoding="utf-8") as handle:
        handle.write(source)
