from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import yaml

from tools import package_framework as packaging


class PackageFrameworkTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        (self.root / "docs").mkdir()
        (self.root / "VERSION").write_text("0.1.0\n", encoding="utf-8")
        (self.root / "docs" / "VERSION-FRAMEWORK").write_text("0.1.0\n", encoding="utf-8")
        (self.root / "src").mkdir()
        (self.root / "src" / "one.txt").write_bytes(b"one\n")
        self.document = {
            "schema_version": 1,
            "package": dict(packaging.EXPECTED_PACKAGE),
            "entries": [
                {"source": "src/one.txt", "destination": "docs/one.txt", "classification": "required", "mode": "copy"}
            ],
            "exclusions": [{"path": "src/", "reason": "Source files are selected explicitly."}],
        }
        (self.root / "package-manifest.yaml").write_text(
            yaml.safe_dump(self.document, sort_keys=False), encoding="utf-8"
        )

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def assert_invalid(self, document: dict, message: str) -> None:
        with self.assertRaisesRegex(packaging.PackageError, message):
            packaging.validate_manifest(document, self.root)

    def test_valid_manifest_processing_and_exclusion_does_not_filter_explicit_entry(self) -> None:
        entries, version = packaging.validate_manifest(self.document, self.root)
        self.assertEqual(version, "0.1.0")
        self.assertEqual(entries[0]["destination"], "docs/one.txt")

    def test_missing_source(self) -> None:
        self.document["entries"][0]["source"] = "src/missing.txt"
        self.assert_invalid(self.document, "missing or is not a regular file")

    def test_duplicate_destinations(self) -> None:
        self.document["entries"].append(dict(self.document["entries"][0], source="src/one.txt"))
        self.assert_invalid(self.document, "duplicate destination")

    def test_case_insensitive_destination_collision(self) -> None:
        self.document["entries"].append(
            dict(self.document["entries"][0], destination="DOCS/ONE.txt")
        )
        self.assert_invalid(self.document, "case-insensitive")

    def test_unsafe_paths_and_repository_escape(self) -> None:
        for destination in ("../outside", "/rooted", "C:/drive", "docs/CON.txt", "docs/a?.txt", "docs/trailing."):
            with self.subTest(destination=destination):
                candidate = yaml.safe_load(yaml.safe_dump(self.document))
                candidate["entries"][0]["destination"] = destination
                self.assert_invalid(candidate, "unsafe|relative|Windows|invalid")
        self.document["entries"][0]["source"] = "../outside.txt"
        self.assert_invalid(self.document, "unsafe")

    def test_source_symlink_is_rejected(self) -> None:
        outside_temporary = tempfile.TemporaryDirectory()
        try:
            outside = Path(outside_temporary.name) / "outside-package-source.txt"
            outside.write_text("outside", encoding="utf-8")
            link = self.root / "src" / "linked.txt"
            try:
                link.symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("symbolic links are unavailable")
            self.document["entries"][0]["source"] = "src/linked.txt"
            (self.root / "package-manifest.yaml").write_text(
                yaml.safe_dump(self.document, sort_keys=False), encoding="utf-8"
            )
            with self.assertRaisesRegex(packaging.PackageError, "resolves outside the repository"):
                packaging.build(self.root, output_dir=self.root / "test-dist")
        finally:
            outside_temporary.cleanup()

    def test_duplicate_yaml_mapping_keys_are_rejected(self) -> None:
        manifest = self.root / "duplicate.yaml"
        manifest.write_text("schema_version: 1\nschema_version: 1\n", encoding="utf-8")
        with self.assertRaisesRegex(packaging.PackageError, "duplicate YAML mapping key"):
            packaging.load_manifest(manifest)

    def test_file_directory_destination_conflict(self) -> None:
        (self.root / "src" / "two.txt").write_text("two", encoding="utf-8")
        self.document["entries"].append(
            {"source": "src/two.txt", "destination": "docs/one.txt/child.txt", "classification": "required", "mode": "copy"}
        )
        self.assert_invalid(self.document, "file/directory destination conflict")

    def test_version_mismatch(self) -> None:
        (self.root / "docs" / "VERSION-FRAMEWORK").write_text("0.2.0\n", encoding="utf-8")
        self.assert_invalid(self.document, "version mismatch")

    def test_build_archive_contents_and_empty_directory_extraction(self) -> None:
        output = self.root / "dist"
        archive = packaging.build(self.root, output_dir=output)
        with zipfile.ZipFile(archive) as zipped:
            self.assertEqual(zipped.namelist(), ["docs/one.txt"])
            self.assertEqual(zipped.read("docs/one.txt"), b"one\n")
            extract = self.root / "empty-project"
            zipped.extractall(extract)
        self.assertEqual((extract / "docs" / "one.txt").read_bytes(), b"one\n")

    def test_build_is_reproducible(self) -> None:
        first = packaging.build(self.root, output_dir=self.root / "dist")
        first_bytes = first.read_bytes()
        second = packaging.build(self.root, output_dir=self.root / "dist")
        self.assertEqual(first_bytes, second.read_bytes())

    def test_archive_temporary_directory_uses_windows_mkdir_and_cleans_up(self) -> None:
        output = self.root / "dist"
        output.mkdir()
        real_mkdir = packaging.os.mkdir

        with mock.patch.object(packaging, "_WINDOWS", True), mock.patch.object(
            packaging.os, "mkdir", wraps=real_mkdir
        ) as mkdir:
            with packaging._archive_temporary_directory(output) as temporary:
                self.assertTrue(temporary.is_dir())
                self.assertEqual(temporary.parent, output)
                mkdir.assert_called_once_with(temporary)

        self.assertFalse(temporary.exists())

    def test_windows_platform_flag_matches_runtime(self) -> None:
        self.assertEqual(packaging._WINDOWS, os.name == "nt")

    def test_archive_temporary_directory_uses_temporary_directory_on_posix(self) -> None:
        output = self.root / "dist"
        output.mkdir()
        real_temporary_directory = packaging.tempfile.TemporaryDirectory

        with mock.patch.object(packaging, "_WINDOWS", False), mock.patch.object(
            packaging.tempfile,
            "TemporaryDirectory",
            wraps=real_temporary_directory,
        ) as temporary_directory:
            with packaging._archive_temporary_directory(output) as temporary:
                self.assertTrue(temporary.is_dir())
                self.assertEqual(temporary.parent, output)

        temporary_directory.assert_called_once_with(
            prefix=packaging._ARCHIVE_TEMP_PREFIX,
            suffix=packaging._ARCHIVE_TEMP_SUFFIX,
            dir=output,
        )
        self.assertFalse(temporary.exists())

    def test_windows_archive_temporary_directory_collision_preserves_existing_directory(self) -> None:
        output = self.root / "dist"
        output.mkdir()
        collision = output / f"{packaging._ARCHIVE_TEMP_PREFIX}collision{packaging._ARCHIVE_TEMP_SUFFIX}"
        collision.mkdir()
        sentinel = collision / "keep.txt"
        sentinel.write_text("preserve", encoding="utf-8")
        fresh = output / f"{packaging._ARCHIVE_TEMP_PREFIX}fresh{packaging._ARCHIVE_TEMP_SUFFIX}"

        with mock.patch.object(packaging, "_WINDOWS", True), mock.patch.object(
            packaging.secrets, "token_hex", side_effect=("collision", "fresh")
        ):
            with packaging._archive_temporary_directory(output) as temporary:
                self.assertEqual(temporary, fresh)
                self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")

        self.assertTrue(collision.is_dir())
        self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")
        self.assertFalse(fresh.exists())

    def test_windows_archive_temporary_directory_cleans_up_after_exception(self) -> None:
        output = self.root / "dist"
        output.mkdir()
        temporary = None

        with mock.patch.object(packaging, "_WINDOWS", True):
            with self.assertRaisesRegex(RuntimeError, "build failed"):
                with packaging._archive_temporary_directory(output) as temporary:
                    raise RuntimeError("build failed")

        self.assertIsNotNone(temporary)
        self.assertFalse(temporary.exists())

    def test_build_failure_cleans_windows_archive_temporary_directory(self) -> None:
        output = self.root / "dist"
        with mock.patch.object(packaging, "_WINDOWS", True), mock.patch.object(
            packaging, "verify_archive", side_effect=packaging.PackageError("verification failed")
        ):
            with self.assertRaisesRegex(packaging.PackageError, "verification failed"):
                packaging.build(self.root, output_dir=output)

        self.assertEqual(list(output.iterdir()), [])

    @unittest.skipUnless(os.name == "nt", "NTFS ACL inheritance can only be checked on Windows")
    def test_windows_archive_temporary_directory_inherits_parent_dacl(self) -> None:
        icacls = shutil.which("icacls.exe") or shutil.which("icacls")
        if icacls is None:
            self.skipTest("icacls is unavailable for the native ACL check")

        output = self.root / "acl-parent"
        output.mkdir()

        def inherited_aces(path: Path) -> list[tuple[str, str]]:
            result = subprocess.run(
                [icacls, str(path)], check=True, capture_output=True, text=True
            )
            entries = []
            for line in result.stdout.splitlines():
                if line.startswith(str(path)):
                    line = line[len(str(path)) :].strip()
                else:
                    line = line.strip()
                separator = line.find(":(")
                if separator < 0:
                    continue
                principal = line[:separator].casefold()
                ace = line[separator + 1 :]
                if ace.startswith("(I)"):
                    entries.append((principal, ace))
            return entries

        with mock.patch.object(packaging, "_WINDOWS", True):
            with packaging._archive_temporary_directory(output) as temporary:
                parent_aces = inherited_aces(output)
                child_aces = inherited_aces(temporary)
                self.assertTrue(parent_aces, "test parent exposes no inherited ACEs")
                self.assertTrue(
                    set(parent_aces) & set(child_aces),
                    "temporary archive directory did not inherit a parent ACE",
                )

        self.assertFalse(temporary.exists())

    def test_failed_build_preserves_existing_archive(self) -> None:
        output = self.root / "dist"
        archive = packaging.build(self.root, output_dir=output)
        original_bytes = archive.read_bytes()
        broken_document = yaml.safe_load((self.root / "package-manifest.yaml").read_text(encoding="utf-8"))
        broken_document["entries"][0]["source"] = "src/missing.txt"
        (self.root / "package-manifest.yaml").write_text(
            yaml.safe_dump(broken_document, sort_keys=False), encoding="utf-8"
        )

        with self.assertRaisesRegex(packaging.PackageError, "existing archive.*left unchanged"):
            packaging.build(self.root, output_dir=output)

        self.assertEqual(archive.read_bytes(), original_bytes)

    def test_default_output_rejects_symlink_escaping_repository(self) -> None:
        outside_temporary = tempfile.TemporaryDirectory()
        try:
            outside = Path(outside_temporary.name)
            sentinel = outside / "keep.txt"
            sentinel.write_bytes(b"preserve outside directory")
            dist_link = self.root / "dist"
            try:
                dist_link.symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("symbolic links are unavailable")

            with self.assertRaisesRegex(packaging.PackageError, "symbolic link|resolve inside"):
                packaging.build(self.root)

            self.assertEqual(sentinel.read_bytes(), b"preserve outside directory")
            self.assertEqual(list(outside.iterdir()), [sentinel])
        finally:
            outside_temporary.cleanup()

    def test_default_output_rejects_resolved_directory_outside_repository(self) -> None:
        outside = self.root.parent / "outside-dist"
        with self.assertRaisesRegex(packaging.PackageError, "must resolve inside the repository"):
            packaging._validate_default_output_dir(self.root, outside)

    def test_explicit_output_dir_may_be_outside_repository(self) -> None:
        outside_temporary = tempfile.TemporaryDirectory()
        try:
            archive = packaging.build(self.root, output_dir=Path(outside_temporary.name))
            self.assertTrue(archive.is_file())
            self.assertEqual(archive.parent, Path(outside_temporary.name))
        finally:
            outside_temporary.cleanup()

    def test_collision_check_reports_without_changing_existing_project(self) -> None:
        project = self.root / "existing-project"
        (project / "docs").mkdir(parents=True)
        existing = project / "docs" / "one.txt"
        existing.write_text("preserve me", encoding="utf-8")
        before = existing.read_bytes()
        collisions = packaging.check_destination_collisions(project, ["docs/one.txt"])
        self.assertEqual(collisions, ["docs/one.txt"])
        self.assertEqual(existing.read_bytes(), before)

    def test_collision_check_finds_case_only_filename_difference(self) -> None:
        project = self.root / "case-project"
        existing = project / "Docs" / "One.TXT"
        existing.parent.mkdir(parents=True)
        existing.write_bytes(b"preserve case-only collision")
        before = existing.read_bytes()

        collisions = packaging.check_destination_collisions(project, ["docs/one.txt"])

        self.assertEqual(collisions, ["docs/one.txt"])
        self.assertEqual(existing.read_bytes(), before)

    def test_collision_check_finds_file_blocking_required_directory(self) -> None:
        project = self.root / "file-parent-project"
        project.mkdir()
        blocker = project / "docs"
        blocker.write_bytes(b"preserve blocking file")
        before = blocker.read_bytes()

        collisions = packaging.check_destination_collisions(project, ["docs/one.txt"])

        self.assertEqual(collisions, ["docs/one.txt"])
        self.assertEqual(blocker.read_bytes(), before)

    def test_collision_check_finds_directory_blocking_required_file(self) -> None:
        project = self.root / "directory-target-project"
        target = project / "docs" / "one.txt"
        target.mkdir(parents=True)
        sentinel = target / "keep.txt"
        sentinel.write_bytes(b"preserve blocking directory")
        before = sentinel.read_bytes()

        collisions = packaging.check_destination_collisions(project, ["docs/one.txt"])

        self.assertEqual(collisions, ["docs/one.txt"])
        self.assertEqual(sentinel.read_bytes(), before)

    def test_collision_check_finds_symlink_in_destination_parent(self) -> None:
        project = self.root / "symlink-project"
        project.mkdir()
        target = self.root / "symlink-target"
        target.mkdir()
        sentinel = target / "keep.txt"
        sentinel.write_bytes(b"preserve symlink target")
        link = project / "docs"
        try:
            link.symlink_to(target, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links are unavailable")
        before = sentinel.read_bytes()

        collisions = packaging.check_destination_collisions(project, ["docs/one.txt"])

        self.assertEqual(collisions, ["docs/one.txt"])
        self.assertTrue(link.is_symlink())
        self.assertEqual(sentinel.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
