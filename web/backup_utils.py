import json
import shutil
import sqlite3
import tempfile
import zipfile
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management import call_command
from django.db import connections
from django.utils import timezone

from .models import BackupRecord


def _db_path() -> Path:
    return Path(settings.DATABASES["default"]["NAME"]).resolve()


def _media_path() -> Path:
    return Path(settings.MEDIA_ROOT).resolve()


def _temp_dir(prefix="hms_backup_") -> Path:
    return Path(tempfile.mkdtemp(prefix=prefix))


def _copy_sqlite_database(output_path: Path):
    connections.close_all()

    src_conn = sqlite3.connect(str(_db_path()))
    try:
        dst_conn = sqlite3.connect(str(output_path))
        try:
            src_conn.backup(dst_conn)
        finally:
            dst_conn.close()
    finally:
        src_conn.close()


def _write_media_to_zip(zip_file: zipfile.ZipFile, media_root: Path):
    if not media_root.exists():
        return

    for path in media_root.rglob("*"):
        if path.is_file():
            arcname = Path("media") / path.relative_to(media_root)
            zip_file.write(path, arcname=str(arcname))


def _save_temp_file_to_record(record: BackupRecord, temp_file: Path, final_name: str):
    with temp_file.open("rb") as fh:
        record.file.save(final_name, File(fh), save=False)

    record.file_size = temp_file.stat().st_size
    record.status = BackupRecord.STATUS_READY
    record.last_error = ""
    record.save()


def create_backup_record(*, backup_type: str, created_by=None, title: str = "", notes: str = "") -> BackupRecord:
    now = timezone.now()
    stamp = now.strftime("%Y%m%d_%H%M%S")

    default_title = {
        BackupRecord.TYPE_JSON: f"JSON backup {stamp}",
        BackupRecord.TYPE_MEDIA: f"Media backup {stamp}",
        BackupRecord.TYPE_FULL: f"Full backup {stamp}",
    }.get(backup_type, f"Backup {stamp}")

    record = BackupRecord.objects.create(
        title=(title or default_title),
        backup_type=backup_type,
        status=BackupRecord.STATUS_PROCESSING,
        created_by=created_by if getattr(created_by, "is_authenticated", False) else None,
        notes=notes or "",
        metadata={},
    )

    temp_root = _temp_dir()
    try:
        if backup_type == BackupRecord.TYPE_JSON:
            out_file = temp_root / f"hms_data_backup_{stamp}.json"

            call_command(
                "dumpdata",
                "web",
                "auth.group",
                exclude=[
                    "web.backuprecord",
                    "contenttypes",
                    "auth.permission",
                    "admin.logentry",
                    "sessions",
                ],
                natural_foreign=True,
                natural_primary=True,
                use_base_manager=True,
                indent=2,
                output=str(out_file),
                verbosity=0,
            )

            record.metadata = {
                "kind": "json_data_only",
                "created_at": now.isoformat(),
                "includes_media": False,
            }
            record.save(update_fields=["metadata", "updated_at"])
            _save_temp_file_to_record(record, out_file, out_file.name)

        elif backup_type == BackupRecord.TYPE_MEDIA:
            out_file = temp_root / f"hms_media_backup_{stamp}.zip"

            with zipfile.ZipFile(out_file, "w", zipfile.ZIP_DEFLATED) as zf:
                _write_media_to_zip(zf, _media_path())

            record.metadata = {
                "kind": "media_only",
                "created_at": now.isoformat(),
                "includes_media": True,
            }
            record.save(update_fields=["metadata", "updated_at"])
            _save_temp_file_to_record(record, out_file, out_file.name)

        elif backup_type == BackupRecord.TYPE_FULL:
            out_file = temp_root / f"hms_full_backup_{stamp}.zip"
            db_copy = temp_root / "db.sqlite3"
            manifest = temp_root / "manifest.json"

            _copy_sqlite_database(db_copy)

            manifest.write_text(
                json.dumps(
                    {
                        "backup_type": "FULL",
                        "created_at": now.isoformat(),
                        "db_file": "db.sqlite3",
                        "media_folder": "media",
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )

            with zipfile.ZipFile(out_file, "w", zipfile.ZIP_DEFLATED) as zf:
                zf.write(db_copy, arcname="db.sqlite3")
                zf.write(manifest, arcname="manifest.json")
                _write_media_to_zip(zf, _media_path())

            record.metadata = {
                "kind": "database_and_media",
                "created_at": now.isoformat(),
                "includes_media": True,
            }
            record.save(update_fields=["metadata", "updated_at"])
            _save_temp_file_to_record(record, out_file, out_file.name)

        else:
            raise ValueError("Unsupported backup type.")

    except Exception as exc:
        record.status = BackupRecord.STATUS_FAILED
        record.last_error = str(exc)
        record.save(update_fields=["status", "last_error", "updated_at"])
        raise
    finally:
        shutil.rmtree(temp_root, ignore_errors=True)

    return record


def _extract_zip_to_temp(zip_path: Path, prefix="hms_restore_") -> Path:
    temp_root = _temp_dir(prefix=prefix)
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(temp_root)
    return temp_root


def _find_db_file(root: Path):
    for pattern in ("db.sqlite3", "*.sqlite3", "*.sqlite", "*.db"):
        matches = list(root.rglob(pattern))
        if matches:
            return matches[0]
    return None


def _find_media_dir(root: Path):
    direct = root / "media"
    if direct.exists() and direct.is_dir():
        return direct
    return None


def _restore_media_tree(source_media: Path):
    target_media = _media_path()

    if target_media.exists():
        shutil.rmtree(target_media)

    shutil.copytree(source_media, target_media)


def _recreate_backup_record_reference(
    *,
    file_name: str,
    title: str,
    backup_type: str,
    file_size: int = 0,
    notes: str = "",
    metadata: dict | None = None,
    status: str = BackupRecord.STATUS_READY,
    restored=False,
):
    try:
        record = BackupRecord.objects.create(
            title=title,
            backup_type=backup_type,
            file=file_name,
            file_size=file_size,
            notes=notes,
            metadata=metadata or {},
            status=status,
            restored_at=timezone.now() if restored else None,
        )
        return record
    except Exception:
        return None


def restore_backup_record(record: BackupRecord, restored_by=None):
    """
    Returns dict:
    {
        "mode": "redirect"|"html",
        "message": "...",
    }
    """
    if not record.file:
        raise ValueError("Backup file is missing.")

    backup_path = Path(record.file.path)
    if not backup_path.exists():
        raise FileNotFoundError("Backup file was not found on disk.")

    # automatic safety backup
    safety = create_backup_record(
        backup_type=BackupRecord.TYPE_FULL,
        created_by=restored_by,
        title=f"Safety backup before restore {timezone.now():%Y%m%d_%H%M%S}",
        notes=f"Automatic restore point before restoring backup #{record.pk}.",
    )
    safety_file_name = safety.file.name
    safety_file_size = safety.file_size

    if record.backup_type == BackupRecord.TYPE_MEDIA:
        temp_root = _extract_zip_to_temp(backup_path, prefix="hms_restore_media_")
        try:
            media_dir = _find_media_dir(temp_root)
            if not media_dir:
                raise ValueError("Media folder not found inside backup zip.")

            _restore_media_tree(media_dir)

            record.status = BackupRecord.STATUS_RESTORED
            record.restored_at = timezone.now()
            record.restored_by = restored_by if getattr(restored_by, "is_authenticated", False) else None
            record.last_error = ""
            record.save(update_fields=["status", "restored_at", "restored_by", "last_error", "updated_at"])

            return {
                "mode": "redirect",
                "message": "Media backup restored successfully.",
            }
        finally:
            shutil.rmtree(temp_root, ignore_errors=True)

    if record.backup_type == BackupRecord.TYPE_JSON:
        original_info = {
            "file_name": record.file.name,
            "title": record.title,
            "backup_type": record.backup_type,
            "file_size": record.file_size,
            "notes": record.notes,
            "metadata": record.metadata,
        }

        call_command("flush", interactive=False, verbosity=0)
        call_command("loaddata", str(backup_path), verbosity=0)

        _recreate_backup_record_reference(
            file_name=safety_file_name,
            title=f"Safety backup before JSON restore {timezone.now():%Y-%m-%d %H:%M}",
            backup_type=BackupRecord.TYPE_FULL,
            file_size=safety_file_size,
            notes="Automatic safety backup created before JSON restore.",
            metadata={"auto_created": True},
            status=BackupRecord.STATUS_READY,
            restored=False,
        )

        _recreate_backup_record_reference(
            file_name=original_info["file_name"],
            title=original_info["title"] or "Restored JSON backup",
            backup_type=original_info["backup_type"],
            file_size=original_info["file_size"],
            notes=original_info["notes"],
            metadata=original_info["metadata"] or {},
            status=BackupRecord.STATUS_RESTORED,
            restored=True,
        )

        return {
            "mode": "html",
            "message": "JSON backup restored successfully. Please sign in again.",
        }

    if record.backup_type == BackupRecord.TYPE_FULL:
        temp_root = _extract_zip_to_temp(backup_path, prefix="hms_restore_full_")
        try:
            db_file = _find_db_file(temp_root)
            if not db_file:
                raise ValueError("Database file not found inside full backup.")

            media_dir = _find_media_dir(temp_root)
            current_db = _db_path()

            connections.close_all()
            shutil.copy2(db_file, current_db)

            if media_dir and media_dir.exists():
                _restore_media_tree(media_dir)

            try:
                BackupRecord.objects.filter(file=record.file.name).update(
                    status=BackupRecord.STATUS_RESTORED,
                    restored_at=timezone.now(),
                    restored_by=restored_by if getattr(restored_by, "is_authenticated", False) else None,
                    last_error="",
                )
            except Exception:
                pass

            try:
                _recreate_backup_record_reference(
                    file_name=safety_file_name,
                    title=f"Safety backup before FULL restore {timezone.now():%Y-%m-%d %H:%M}",
                    backup_type=BackupRecord.TYPE_FULL,
                    file_size=safety_file_size,
                    notes="Automatic safety backup created before full restore.",
                    metadata={"auto_created": True},
                    status=BackupRecord.STATUS_READY,
                    restored=False,
                )
            except Exception:
                pass

            return {
                "mode": "html",
                "message": "Full backup restored successfully. Please sign in again. On local SQLite development, restart the Django server once.",
            }
        finally:
            shutil.rmtree(temp_root, ignore_errors=True)

    raise ValueError("Unsupported restore type.")