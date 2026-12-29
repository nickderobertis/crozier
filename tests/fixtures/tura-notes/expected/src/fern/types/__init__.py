



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .application_acknowledgment import ApplicationAcknowledgment
    from .create_note_request_if_none_match import CreateNoteRequestIfNoneMatch
    from .deleted import Deleted
    from .deleted_outcome import DeletedOutcome
    from .detailed_page import DetailedPage
    from .error import Error
    from .health import Health
    from .health_status import HealthStatus
    from .hit import Hit
    from .list_notes_response import ListNotesResponse
    from .listed_note import ListedNote
    from .moved import Moved
    from .note import Note
    from .page import Page
    from .publish_sync_revision_response import PublishSyncRevisionResponse
    from .search import Search
    from .search_mode import SearchMode
    from .sync_attachment import SyncAttachment
    from .sync_branch import SyncBranch
    from .sync_capacity import SyncCapacity
    from .sync_device import SyncDevice
    from .sync_devices_response import SyncDevicesResponse
    from .sync_page import SyncPage
    from .sync_publication import SyncPublication
    from .sync_revision import SyncRevision
    from .text import Text
    from .workspace import Workspace
    from .workspace_permissions_item import WorkspacePermissionsItem
    from .workspaces import Workspaces
    from .write import Write
_dynamic_imports: typing.Dict[str, str] = {
    "ApplicationAcknowledgment": ".application_acknowledgment",
    "CreateNoteRequestIfNoneMatch": ".create_note_request_if_none_match",
    "Deleted": ".deleted",
    "DeletedOutcome": ".deleted_outcome",
    "DetailedPage": ".detailed_page",
    "Error": ".error",
    "Health": ".health",
    "HealthStatus": ".health_status",
    "Hit": ".hit",
    "ListNotesResponse": ".list_notes_response",
    "ListedNote": ".listed_note",
    "Moved": ".moved",
    "Note": ".note",
    "Page": ".page",
    "PublishSyncRevisionResponse": ".publish_sync_revision_response",
    "Search": ".search",
    "SearchMode": ".search_mode",
    "SyncAttachment": ".sync_attachment",
    "SyncBranch": ".sync_branch",
    "SyncCapacity": ".sync_capacity",
    "SyncDevice": ".sync_device",
    "SyncDevicesResponse": ".sync_devices_response",
    "SyncPage": ".sync_page",
    "SyncPublication": ".sync_publication",
    "SyncRevision": ".sync_revision",
    "Text": ".text",
    "Workspace": ".workspace",
    "WorkspacePermissionsItem": ".workspace_permissions_item",
    "Workspaces": ".workspaces",
    "Write": ".write",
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
    "ApplicationAcknowledgment",
    "CreateNoteRequestIfNoneMatch",
    "Deleted",
    "DeletedOutcome",
    "DetailedPage",
    "Error",
    "Health",
    "HealthStatus",
    "Hit",
    "ListNotesResponse",
    "ListedNote",
    "Moved",
    "Note",
    "Page",
    "PublishSyncRevisionResponse",
    "Search",
    "SearchMode",
    "SyncAttachment",
    "SyncBranch",
    "SyncCapacity",
    "SyncDevice",
    "SyncDevicesResponse",
    "SyncPage",
    "SyncPublication",
    "SyncRevision",
    "Text",
    "Workspace",
    "WorkspacePermissionsItem",
    "Workspaces",
    "Write",
]
