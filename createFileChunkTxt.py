"""Combine a project's readable files and SQLite dumps into an indexed TXT.

Usage: python createFileChunkTxt.py [project_directory] [-o output.txt]
By default, the project directory is the directory containing this script.
"""

"""
note : fast 
    copy -> python createFileChunkTxt.py && cat ProjectSnapshot.txt | pbcopy
"""

import argparse
import ast
import codecs
from dataclasses import dataclass
import io
import os
from pathlib import Path
import sqlite3
import tempfile
import tokenize


OUTPUT_NAME = "ProjectSnapshot.txt"
SEPARATOR = "=" * 50
EXCLUDED_DIRECTORIES = {
    ".git", ".idea", ".vscode", ".ssh", ".venv", "venv", "env",
    "virtualenv", "__pycache__", ".pytest_cache", ".mypy_cache",
    ".ruff_cache", ".cache", "node_modules", "build", "dist", "out",
    "target", ".tox", ".nox", "site-packages",
}
EXCLUDED_FILES = {
    ".ds_store", "thumbs.db", "desktop.ini", "credentials.json",
    "secrets.json", ".netrc", ".npmrc", ".pypirc", OUTPUT_NAME.lower(),
    "javaprogramintxtfilefusedtogether.txt",
}
EXCLUDED_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".jks", ".kdbx"}
SQLITE_HEADER = b"SQLite format 3\x00"


@dataclass
class FileInfo:
    path: str
    start: int  # First line of the block, before the index is added.
    end: int    # Last line of the block, inclusive.
    content_start: int
    content_count: int
    kind: str


@dataclass
class ClassInfo:
    path: str
    name: str
    start: int
    end: int


def excluded_directory(name: str) -> bool:
    name = name.lower()
    return name in EXCLUDED_DIRECTORIES or name.startswith((".venv_", "venv_", "venv-", ".venv-")) or name.endswith(".egg-info")


def excluded_file(path: Path) -> bool:
    name = path.name.lower()
    return (
        name in EXCLUDED_FILES
        or name == ".env"
        or name.startswith((".env.", "id_ed25519", "id_rsa", "id_ecdsa", "id_dsa"))
        or path.suffix.lower() in EXCLUDED_SUFFIXES
        or name.endswith(("-wal", "-shm", "-journal", ".pyc", ".pyo"))
    )


def walk_project(root: Path, output: Path, warnings: list[str]):
    """Walk files in deterministic order without following symbolic links."""
    def on_error(error):
        warnings.append(str(error))

    for directory, folders, filenames in os.walk(root, onerror=on_error):
        folder = Path(directory)
        folders[:] = sorted(
            name for name in folders
            if not excluded_directory(name) and not (folder / name).is_symlink()
        )
        for name in sorted(filenames):
            path = folder / name
            if path == output or path.is_symlink() or excluded_file(path):
                continue
            if path.is_file():
                yield path


def dump_sqlite(path: Path) -> str:
    """Open an existing SQLite database read-only and produce SQL text."""
    connection = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        return "\n".join(connection.iterdump()) + "\n"
    finally:
        connection.close()


def read_content(path: Path) -> tuple[str, str] | None:
    """Return (content, kind), or None for binary/unsupported files."""
    with path.open("rb") as file:
        prefix = file.read(16)
        if prefix == SQLITE_HEADER:
            return dump_sqlite(path), "SQLite SQL dump"
        raw = prefix + file.read()

    try:
        if raw.startswith((codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)):
            text = raw.decode("utf-32")
        elif raw.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
            text = raw.decode("utf-16")
        elif path.suffix.lower() in {".py", ".pyw", ".pyi"}:
            encoding, _ = tokenize.detect_encoding(io.BytesIO(raw).readline)
            text = raw.decode(encoding)
        else:
            text = raw.decode("utf-8-sig")
    except (UnicodeError, SyntaxError, LookupError):
        return None

    # Reject binary files that happen to decode successfully as text.
    if any((ord(char) < 32 and char not in "\t\n\r\f\v") or ord(char) == 127 for char in text):
        return None

    return text, "Text"


def source_lines(text: str) -> list[str]:
    """Normalize line endings and keep empty lines within the source."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if not text:
        return []
    if text.endswith("\n"):
        text = text[:-1]
    return text.split("\n")


def find_classes(text: str, relative_path: str, first_line: int) -> list[ClassInfo]:
    """Index Python classes without importing or executing the source."""
    tree = ast.parse(text, filename=relative_path)
    result = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            start = min([node.lineno] + [decorator.lineno for decorator in node.decorator_list])
            end = node.end_lineno or node.lineno
            result.append(ClassInfo(relative_path, node.name, first_line + start - 1, first_line + end - 1))
    return sorted(result, key=lambda item: (item.start, item.end, item.name))


def createFileChunkTxt(root: Path, output: Path) -> Path:
    root = root.resolve()
    output = output.resolve()
    if not root.is_dir():
        raise NotADirectoryError(root)
    if output.suffix.lower() != ".txt":
        raise ValueError("The output must be a .txt file.")

    content_lines: list[str] = []
    files: list[FileInfo] = []
    classes: list[ClassInfo] = []
    warnings: list[str] = []
    skipped = 0

    for path in walk_project(root, output, warnings):
        relative_path = path.relative_to(root).as_posix()
        try:
            loaded = read_content(path)
        except (OSError, sqlite3.Error) as error:
            warnings.append(f"{relative_path}: {error}")
            continue
        if loaded is None:
            skipped += 1
            continue
        text, kind = loaded
        lines = source_lines(text)

        start = len(content_lines) + 1
        content_lines.extend([SEPARATOR, f"FILE: {relative_path}", SEPARATOR])
        if kind != "Text":
            content_lines.append(f"FORMAT: {kind}")
        content_start = len(content_lines) + 1
        content_lines.extend(lines)
        end = len(content_lines)
        files.append(FileInfo(relative_path, start, end, content_start, len(lines), kind))
        content_lines.append("")

        if path.suffix.lower() in {".py", ".pyw", ".pyi"} and kind == "Text":
            try:
                classes.extend(find_classes("\n".join(lines), relative_path, content_start))
            except (SyntaxError, ValueError, RecursionError) as error:
                warnings.append(f"{relative_path}: class index unavailable ({error})")

    file_header = [SEPARATOR, "BIBLIOGRAPHY / FILE INDEX", SEPARATOR]
    class_header = [SEPARATOR, "PYTHON CLASS INDEX", SEPARATOR]
    # Account for both headers, both indexes and the two blank lines.
    offset = len(file_header) + len(files) + 1 + len(class_header) + len(classes) + 1

    index = file_header.copy()
    for info in files:
        start, end = info.start + offset, info.end + offset
        if info.content_count:
            source_start = info.content_start + offset
            source_end = source_start + info.content_count - 1
            bounds = f"content {source_start}-{source_end}"
        else:
            bounds = "empty content"
        index.append(f"{info.path} | lines {start}-{end} | {bounds} | {info.content_count} content lines | {info.kind}")

    index.extend(["", *class_header])
    for info in classes:
        index.append(f"{info.path} :: {info.name} | lines {info.start + offset}-{info.end + offset}")
    index.append("")
    assert len(index) == offset

    output.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically: a failed export does not destroy the previous snapshot.
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=output.parent, delete=False) as file:
            temporary = Path(file.name)
            for line in index + content_lines:
                file.write(line + "\n")
        temporary.replace(output)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()

    print(f"Fusion complete: {output}")
    print(f"Files: {len(files)} | Python classes: {len(classes)} | Binary/unsupported files skipped: {skipped}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("-o", "--output", type=Path, help="Output path; relative paths are resolved from the project root.")
    arguments = parser.parse_args()
    root = arguments.root.resolve()
    output = root / (arguments.output or OUTPUT_NAME)
    createFileChunkTxt(root, output)
