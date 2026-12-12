#!/usr/bin/env python3
"""Validate and build the Development Framework adopter package."""

from __future__ import annotations

import argparse
import os
import re
import secrets
import shutil
import stat
import sys
import tempfile
import zipfile
from contextlib import contextmanager
from pathlib import Path, PurePosixPath
from typing import Any, Iterator

import yaml


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "package-manifest.yaml"
_WINDOWS = os.name == "nt"
_ARCHIVE_TEMP_PREFIX = ".development-framework-"
_ARCHIVE_TEMP_SUFFIX = ".tmp"
_TEMP_DIR_ATTEMPTS = 100
EXPECTED_PACKAGE = {
    "name": "development-framework",
    "archive_root": ".",
    "wrapper_directory": False,
    "collision_policy": "stop-and-require-explicit-resolution",
    "inclusion_policy": "explicit-entry-allowlist",
    "exclusion_path_scope": "repository-relative",
    "exclusion_policy": "safeguards-only; prevent implicit discovery; explicit entries always take precedence and are never canceled",
}
CLASSIFICATIONS = {
    "required",
    "expected-optional",
    "working-area",
    "temporary-integration-helper",
}
MODES = {"copy", "starter-template"}
VERSION_RE = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\Z")
WINDOWS_INVALID = set('<>:"|?*')
WINDOWS_RESERVED = re.compile(r"(?i)^(CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:\..*)?$")


class PackageError(Exception):
    """A user-actionable package validation or build error."""


class UniqueKeyLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate mapping keys."""


def _construct_unique_mapping(loader: UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    loader.flatten_mapping(node)
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            duplicate = key in result
        except TypeError as exc:
            raise PackageError("YAML mapping keys must be scalar values") from exc
        if duplicate:
            raise PackageError(f"duplicate YAML mapping key: {key!r}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_unique_mapping
)


def load_manifest(path: Path = MANIFEST_PATH) -> dict[str, Any]:
    try:
        with path.open("r", encoding="utf-8") as stream:
            document = yaml.load(stream, Loader=UniqueKeyLoader)
    except (OSError, yaml.YAMLError, PackageError) as exc:
        raise PackageError(f"cannot read manifest {path}: {exc}") from exc
    if not isinstance(document, dict):
        raise PackageError("manifest must be a YAML mapping")
    return document


def _require_mapping(value: Any, label: str) -> dict:
    if not isinstance(value, dict):
        raise PackageError(f"{label} must be a mapping")
    return value


def _require_string(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise PackageError(f"{label} must be a nonempty string")
    return value


def _validate_relative_path(raw: Any, label: str, *, destination: bool, allow_glob: bool = False) -> str:
    value = _require_string(raw, label)
    if "\\" in value:
        raise PackageError(f"{label} must use forward slashes: {value!r}")
    if value.startswith("/") or re.match(r"^[A-Za-z]:", value):
        raise PackageError(f"{label} must be relative: {value!r}")
    if any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise PackageError(f"{label} contains control characters: {value!r}")
    parts = value.split("/")
    if allow_glob and parts[-1] == "":
        parts.pop()
    if any(part in ("", ".", "..") for part in parts):
        raise PackageError(f"unsafe {label}: {value!r}")
    if not destination:
        parts = [part for part in parts if part]
        if any(part in (".", "..") for part in parts):
            raise PackageError(f"unsafe {label}: {value!r}")
        if not allow_glob and any(char in value for char in "*?[]"):
            raise PackageError(f"wildcards are not allowed in {label}: {value!r}")
    if destination:
        for part in parts:
            if part.endswith((".", " ")) or any(char in WINDOWS_INVALID for char in part):
                raise PackageError(f"invalid Windows destination component in {value!r}: {part!r}")
            if WINDOWS_RESERVED.match(part):
                raise PackageError(f"Windows-reserved destination name in {value!r}: {part!r}")
    return value


def _source_file(root: Path, source: str, entry_index: int) -> Path:
    current = root
    contains_symlink = False
    for part in source.split("/"):
        current = current / part
        if current.is_symlink():
            contains_symlink = True
    resolved = current.resolve(strict=False)
    try:
        resolved.relative_to(root.resolve())
    except ValueError as exc:
        raise PackageError(f"entry {entry_index} source {source!r} resolves outside the repository") from exc
    if contains_symlink:
        raise PackageError(f"entry {entry_index} source {source!r}: symbolic-link sources are not supported")
    if not resolved.is_file():
        raise PackageError(f"entry {entry_index} source {source!r} is missing or is not a regular file")
    return resolved


def validate_manifest(document: dict[str, Any], root: Path = ROOT) -> tuple[list[dict[str, str]], str]:
    document = _require_mapping(document, "manifest")
    if type(document.get("schema_version")) is not int or document.get("schema_version") != 1:
        raise PackageError("schema_version must be 1")
    package = _require_mapping(document.get("package"), "package")
    for key, expected in EXPECTED_PACKAGE.items():
        if package.get(key) != expected:
            raise PackageError(f"package.{key} must be {expected!r}")
    entries = document.get("entries")
    if not isinstance(entries, list) or not entries:
        raise PackageError("entries must be a nonempty sequence")
    normalized: list[dict[str, str]] = []
    destination_keys: dict[str, str] = {}
    for index, raw_entry in enumerate(entries, start=1):
        entry = _require_mapping(raw_entry, f"entries[{index}]")
        source = _validate_relative_path(entry.get("source"), f"entries[{index}].source", destination=False)
        destination = _validate_relative_path(entry.get("destination"), f"entries[{index}].destination", destination=True)
        classification = _require_string(entry.get("classification"), f"entries[{index}].classification")
        mode = _require_string(entry.get("mode"), f"entries[{index}].mode")
        if classification not in CLASSIFICATIONS:
            raise PackageError(f"entries[{index}] source {source!r}: unsupported classification {classification!r}")
        if mode not in MODES:
            raise PackageError(f"entries[{index}] source {source!r}: unsupported mode {mode!r}")
        key = destination.casefold()
        if key in destination_keys:
            raise PackageError(
                f"duplicate destination (case-insensitive): {destination!r} conflicts with {destination_keys[key]!r}"
            )
        destination_keys[key] = destination
        _source_file(root, source, index)
        normalized.append({"source": source, "destination": destination})

    paths = sorted(destination_keys)
    for i, folded in enumerate(paths):
        for other in paths[i + 1 :]:
            if other.startswith(folded + "/"):
                raise PackageError(
                    f"file/directory destination conflict: {destination_keys[folded]!r} is a file and parent of {destination_keys[other]!r}"
                )

    exclusions = document.get("exclusions")
    if not isinstance(exclusions, list):
        raise PackageError("exclusions must be a sequence")
    seen_exclusions: set[str] = set()
    for index, raw_exclusion in enumerate(exclusions, start=1):
        exclusion = _require_mapping(raw_exclusion, f"exclusions[{index}]")
        path = _validate_relative_path(exclusion.get("path"), f"exclusions[{index}].path", destination=False, allow_glob=True)
        _require_string(exclusion.get("reason"), f"exclusions[{index}].reason")
        key = path.casefold()
        if key in seen_exclusions:
            raise PackageError(f"duplicate exclusion path: {path!r}")
        seen_exclusions.add(key)

    version = _read_version(root)
    return normalized, version


def _read_version(root: Path) -> str:
    try:
        version = (root / "VERSION").read_text(encoding="utf-8").strip()
        installed = (root / "docs" / "VERSION-FRAMEWORK").read_text(encoding="utf-8").strip()
    except OSError as exc:
        raise PackageError(f"cannot read version files: {exc}") from exc
    if not VERSION_RE.fullmatch(version):
        raise PackageError(f"VERSION must contain a semantic version in MAJOR.MINOR.PATCH form, got {version!r}")
    if installed != version:
        raise PackageError(f"version mismatch: VERSION is {version!r}, docs/VERSION-FRAMEWORK is {installed!r}")
    return version


def validate(root: Path = ROOT, manifest_path: Path | None = None) -> tuple[list[dict[str, str]], str]:
    manifest = load_manifest(manifest_path or root / "package-manifest.yaml")
    return validate_manifest(manifest, root)


def _zip_info(path: str) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3
    info.external_attr = (stat.S_IFREG | 0o644) << 16
    info.flag_bits = 0
    return info


def verify_archive(archive: Path, destinations: list[str]) -> None:
    expected = sorted(destinations)
    try:
        with zipfile.ZipFile(archive, "r") as zipped:
            names = zipped.namelist()
            if len(names) != len(set(names)):
                raise PackageError("archive contains duplicate file paths")
            actual = sorted(names)
            bad_member = zipped.testzip()
    except (OSError, zipfile.BadZipFile) as exc:
        raise PackageError(f"cannot inspect generated archive {archive}: {exc}") from exc
    if bad_member:
        raise PackageError(f"archive contains a corrupt file: {bad_member}")
    if actual != expected:
        missing = sorted(set(expected) - set(actual))
        extra = sorted(set(actual) - set(expected))
        raise PackageError(f"archive contents do not match manifest; missing={missing}, extra={extra}")


def _validate_default_output_dir(root: Path, destination_dir: Path) -> None:
    if destination_dir.is_symlink():
        raise PackageError("default dist output directory must not be a symbolic link")
    try:
        destination_dir.resolve(strict=False).relative_to(root.resolve())
    except ValueError as exc:
        raise PackageError("default dist output directory must resolve inside the repository") from exc


@contextmanager
def _archive_temporary_directory(destination_dir: Path) -> Iterator[Path]:
    """Create a temporary archive directory that inherits the destination ACL on Windows."""
    if not _WINDOWS:
        with tempfile.TemporaryDirectory(
            prefix=_ARCHIVE_TEMP_PREFIX,
            suffix=_ARCHIVE_TEMP_SUFFIX,
            dir=destination_dir,
        ) as temporary:
            yield Path(temporary)
        return

    temporary = None
    for _ in range(_TEMP_DIR_ATTEMPTS):
        candidate = destination_dir / (
            f"{_ARCHIVE_TEMP_PREFIX}{secrets.token_hex(8)}{_ARCHIVE_TEMP_SUFFIX}"
        )
        try:
            os.mkdir(candidate)
        except FileExistsError:
            continue
        temporary = candidate
        break
    if temporary is None:
        raise FileExistsError(
            f"could not create a unique archive temporary directory in {destination_dir}"
        )

    try:
        yield temporary
    finally:
        shutil.rmtree(temporary)


def _version_hint(root: Path) -> str | None:
    try:
        version = (root / "VERSION").read_text(encoding="utf-8").strip()
    except OSError:
        return None
    return version if VERSION_RE.fullmatch(version) else None


def build(root: Path = ROOT, manifest_path: Path | None = None, output_dir: Path | None = None) -> Path:
    uses_default_output = output_dir is None
    destination_dir = output_dir if output_dir is not None else root / "dist"
    archive = None
    if uses_default_output:
        _validate_default_output_dir(root, destination_dir)
    version_hint = _version_hint(root)
    if version_hint is not None:
        archive = destination_dir / f"development-framework-{version_hint}.zip"
    archive_replaced = False
    try:
        entries, version = validate(root, manifest_path)
        archive = destination_dir / f"development-framework-{version}.zip"
        destination_dir.mkdir(parents=True, exist_ok=True)
        if uses_default_output:
            _validate_default_output_dir(root, destination_dir)

        # Staged package files use system temporary storage; the temporary ZIP
        # lives under dist so replacing the final archive stays on one filesystem.
        with tempfile.TemporaryDirectory(prefix="development-framework-") as temporary:
            stage = Path(temporary) / "stage"
            stage.mkdir()
            for index, entry in enumerate(entries, start=1):
                source = _source_file(root, entry["source"], index)
                target = stage.joinpath(*PurePosixPath(entry["destination"]).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
            with _archive_temporary_directory(destination_dir) as archive_temporary_dir:
                temporary_archive = Path(archive_temporary_dir) / archive.name
                with zipfile.ZipFile(
                    temporary_archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9
                ) as zipped:
                    for destination in sorted(entry["destination"] for entry in entries):
                        staged_file = stage.joinpath(*PurePosixPath(destination).parts)
                        zipped.writestr(
                            _zip_info(destination),
                            staged_file.read_bytes(),
                            compress_type=zipfile.ZIP_DEFLATED,
                            compresslevel=9,
                        )
                verify_archive(temporary_archive, [entry["destination"] for entry in entries])
                os.replace(temporary_archive, archive)
                archive_replaced = True
        return archive
    except (PackageError, OSError) as exc:
        message = str(exc)
        if not archive_replaced and archive is not None and archive.is_file():
            message += f"; existing archive {archive} was left unchanged"
        if isinstance(exc, PackageError):
            raise PackageError(message) from exc
        raise PackageError(f"filesystem operation failed: {message}") from exc


def check_destination_collisions(project_root: Path, destinations: list[str]) -> list[str]:
    """Return existing adopter paths that collide; never modifies the project."""
    collisions = []
    for destination in destinations:
        normalized = _validate_relative_path(
            destination, "destination", destination=True
        )
        current = project_root
        parts = PurePosixPath(normalized).parts
        collision = False
        for index, part in enumerate(parts):
            try:
                matches = [
                    child.name
                    for child in current.iterdir()
                    if child.name.casefold() == part.casefold()
                ]
            except OSError:
                # Fail closed if the path cannot be inspected reliably.
                collision = True
                break
            if not matches:
                break
            if len(matches) > 1:
                collision = True
                break
            current = current / matches[0]
            if current.is_symlink():
                collision = True
                break
            if index == len(parts) - 1 or not current.is_dir():
                collision = True
                break
        if collision:
            collisions.append(destination)
    return collisions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate", help="validate the manifest, sources, and version")
    commands.add_parser("build", help="build and verify the versioned ZIP package")
    args = parser.parse_args(argv)
    try:
        if args.command == "validate":
            entries, version = validate()
            print(f"Validated {len(entries)} explicit package entries for version {version}.")
            return 0
        archive = build()
        with zipfile.ZipFile(archive) as zipped:
            count = len(zipped.namelist())
        version = archive.stem.removeprefix("development-framework-")
        print(f"Built and verified {archive.relative_to(ROOT)} ({count} files, version {version}).")
        return 0
    except PackageError as exc:
        print(f"Packaging error: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"Packaging error: filesystem operation failed: {exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
