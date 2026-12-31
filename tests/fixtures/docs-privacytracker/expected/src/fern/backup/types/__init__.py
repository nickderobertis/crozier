



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .backup_snapshots_config_cadence import BackupSnapshotsConfigCadence
    from .get_api_backup_snapshots_response import GetApiBackupSnapshotsResponse
    from .get_api_backup_snapshots_response_snapshots_item import GetApiBackupSnapshotsResponseSnapshotsItem
    from .post_api_backup_preview_response import PostApiBackupPreviewResponse
    from .post_api_backup_restore_request_allow_untrusted import PostApiBackupRestoreRequestAllowUntrusted
_dynamic_imports: typing.Dict[str, str] = {
    "BackupSnapshotsConfigCadence": ".backup_snapshots_config_cadence",
    "GetApiBackupSnapshotsResponse": ".get_api_backup_snapshots_response",
    "GetApiBackupSnapshotsResponseSnapshotsItem": ".get_api_backup_snapshots_response_snapshots_item",
    "PostApiBackupPreviewResponse": ".post_api_backup_preview_response",
    "PostApiBackupRestoreRequestAllowUntrusted": ".post_api_backup_restore_request_allow_untrusted",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "BackupSnapshotsConfigCadence",
    "GetApiBackupSnapshotsResponse",
    "GetApiBackupSnapshotsResponseSnapshotsItem",
    "PostApiBackupPreviewResponse",
    "PostApiBackupRestoreRequestAllowUntrusted",
]
