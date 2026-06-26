"""Restore VordexFX package folders from the root runtime bundle.

This module is intentionally standalone so Docker and ``main.py`` can recover
from incomplete GitHub web uploads where nested folders were omitted.
"""

from __future__ import annotations

import argparse
import shutil
import sys
import zipfile
from pathlib import Path, PurePosixPath

BUNDLE_NAME = "vordex_runtime.zip"
ALLOWED_ROOTS = {"core", "modules", "assets", "webapp", "scripts", "data"}
REQUIRED_FILES = (
    "core/__init__.py",
    "core/db.py",
    "core/domain.py",
    "core/heartbeat.py",
    "core/process_lock.py",
    "core/rate_limit.py",
    "core/utils.py",
    "modules/__init__.py",
    "modules/admin_access.py",
    "modules/advanced_features.py",
    "modules/analytics.py",
    "modules/api_credentials.py",
    "modules/calculator.py",
    "modules/channel_management.py",
    "modules/contest.py",
    "modules/crypto_prices.py",
    "modules/economic_calendar.py",
    "modules/iran_prices.py",
    "modules/league.py",
    "modules/management_suite.py",
    "modules/market_intelligence.py",
    "modules/prices.py",
    "modules/signal.py",
    "modules/signal_image.py",
    "modules/signal_portal.py",
    "modules/signal_reference.py",
    "modules/stock_prices.py",
    "modules/support.py",
    "modules/user_intelligence.py",
    "modules/vip.py",
    "scripts/docker-entrypoint.sh",
    "scripts/healthcheck.py",
    "assets/signal_theme_reference.png",
    "webapp/index.html",
)


class RuntimeBundleError(RuntimeError):
    """Raised when the self-contained runtime bundle cannot be restored."""


def missing_runtime_files(target: Path) -> list[str]:
    """Return required project-relative files that are absent from *target*."""
    return [name for name in REQUIRED_FILES if not (target / name).is_file()]


def _safe_member_path(name: str) -> PurePosixPath | None:
    """Validate an archive member and return its normalized relative path."""
    normalized = name.replace("\\", "/")
    path = PurePosixPath(normalized)
    if path.is_absolute() or not path.parts or ".." in path.parts:
        return None
    if path.parts[0] not in ALLOWED_ROOTS:
        return None
    return path


def ensure_runtime(target: str | Path | None = None, bundle: str | Path | None = None) -> list[str]:
    """Restore missing runtime files and return the restored relative paths.

    Existing files are never overwritten. The archive is CRC-checked and only
    approved project folders can be extracted.
    """
    root = Path(target or Path(__file__).resolve().parent).resolve()
    archive = Path(bundle).resolve() if bundle else root / BUNDLE_NAME
    missing_before = missing_runtime_files(root)
    if not missing_before:
        return []
    if not archive.is_file():
        missing_preview = ", ".join(missing_before[:5])
        raise RuntimeBundleError(
            f"Required project folders are incomplete ({missing_preview}). "
            f"Upload {BUNDLE_NAME} beside main.py or upload the complete core/modules folders."
        )

    restored: list[str] = []
    try:
        with zipfile.ZipFile(archive) as runtime_zip:
            corrupt = runtime_zip.testzip()
            if corrupt:
                raise RuntimeBundleError(f"Runtime bundle is corrupt at: {corrupt}")
            for info in runtime_zip.infolist():
                relative = _safe_member_path(info.filename)
                if relative is None:
                    continue
                destination = root.joinpath(*relative.parts)
                try:
                    destination.relative_to(root)
                except ValueError as exc:
                    raise RuntimeBundleError(f"Unsafe runtime bundle member: {info.filename}") from exc
                if info.is_dir():
                    destination.mkdir(parents=True, exist_ok=True)
                    continue
                if destination.exists():
                    continue
                destination.parent.mkdir(parents=True, exist_ok=True)
                with runtime_zip.open(info, "r") as source, destination.open("wb") as output:
                    shutil.copyfileobj(source, output)
                restored.append(relative.as_posix())
    except zipfile.BadZipFile as exc:
        raise RuntimeBundleError(f"{BUNDLE_NAME} is not a valid ZIP archive") from exc

    missing_after = missing_runtime_files(root)
    if missing_after:
        missing_preview = ", ".join(missing_after[:8])
        raise RuntimeBundleError(f"Runtime restoration is incomplete; still missing: {missing_preview}")
    return restored


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", default=str(Path(__file__).resolve().parent))
    parser.add_argument("--bundle", default=None)
    args = parser.parse_args(argv)
    try:
        restored = ensure_runtime(args.target, args.bundle)
    except RuntimeBundleError as exc:
        print(f"RUNTIME RESTORE ERROR: {exc}", file=sys.stderr)
        return 1
    if restored:
        print(f"Restored {len(restored)} runtime files from {BUNDLE_NAME}.")
    else:
        print("Runtime package folders are complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
