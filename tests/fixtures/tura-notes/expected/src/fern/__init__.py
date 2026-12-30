



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ApplicationAcknowledgment,
        CreateNoteRequestIfNoneMatch,
        Deleted,
        DeletedOutcome,
        DetailedPage,
        Error,
        Health,
        HealthStatus,
        Hit,
        ListNotesResponse,
        ListedNote,
        Moved,
        Note,
        Page,
        PublishSyncRevisionResponse,
        Search,
        SearchMode,
        SyncAttachment,
        SyncBranch,
        SyncCapacity,
        SyncDevice,
        SyncDevicesResponse,
        SyncPage,
        SyncPublication,
        SyncRevision,
        Text,
        Workspace,
        WorkspacePermissionsItem,
        Workspaces,
        Write,
    )
    from .errors import (
        BadRequestError,
        ConflictError,
        ContentTooLargeError,
        ForbiddenError,
        InsufficientStorageError,
        InternalServerError,
        NotFoundError,
        PreconditionError,
        PreconditionFailedError,
        ServiceUnavailableError,
        TooManyRequestsError,
        UnauthorizedError,
        UnsupportedMediaTypeError,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "ApplicationAcknowledgment": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ConflictError": ".errors",
    "ContentTooLargeError": ".errors",
    "CreateNoteRequestIfNoneMatch": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Deleted": ".types",
    "DeletedOutcome": ".types",
    "DetailedPage": ".types",
    "Error": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "Health": ".types",
    "HealthStatus": ".types",
    "Hit": ".types",
    "InsufficientStorageError": ".errors",
    "InternalServerError": ".errors",
    "ListNotesResponse": ".types",
    "ListedNote": ".types",
    "Moved": ".types",
    "NotFoundError": ".errors",
    "Note": ".types",
    "Page": ".types",
    "PreconditionError": ".errors",
    "PreconditionFailedError": ".errors",
    "PublishSyncRevisionResponse": ".types",
    "Search": ".types",
    "SearchMode": ".types",
    "ServiceUnavailableError": ".errors",
    "SyncAttachment": ".types",
    "SyncBranch": ".types",
    "SyncCapacity": ".types",
    "SyncDevice": ".types",
    "SyncDevicesResponse": ".types",
    "SyncPage": ".types",
    "SyncPublication": ".types",
    "SyncRevision": ".types",
    "Text": ".types",
    "TooManyRequestsError": ".errors",
    "UnauthorizedError": ".errors",
    "UnsupportedMediaTypeError": ".errors",
    "Workspace": ".types",
    "WorkspacePermissionsItem": ".types",
    "Workspaces": ".types",
    "Write": ".types",
    "__version__": ".version",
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
    "AsyncFernApi",
    "BadRequestError",
    "ConflictError",
    "ContentTooLargeError",
    "CreateNoteRequestIfNoneMatch",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Deleted",
    "DeletedOutcome",
    "DetailedPage",
    "Error",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "Health",
    "HealthStatus",
    "Hit",
    "InsufficientStorageError",
    "InternalServerError",
    "ListNotesResponse",
    "ListedNote",
    "Moved",
    "NotFoundError",
    "Note",
    "Page",
    "PreconditionError",
    "PreconditionFailedError",
    "PublishSyncRevisionResponse",
    "Search",
    "SearchMode",
    "ServiceUnavailableError",
    "SyncAttachment",
    "SyncBranch",
    "SyncCapacity",
    "SyncDevice",
    "SyncDevicesResponse",
    "SyncPage",
    "SyncPublication",
    "SyncRevision",
    "Text",
    "TooManyRequestsError",
    "UnauthorizedError",
    "UnsupportedMediaTypeError",
    "Workspace",
    "WorkspacePermissionsItem",
    "Workspaces",
    "Write",
    "__version__",
]
