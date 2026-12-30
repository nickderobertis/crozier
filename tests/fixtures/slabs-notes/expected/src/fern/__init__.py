



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ApiKey,
        Attachment,
        Collaborator,
        Note,
        NoteColor,
        NoteInput,
        NoteInputColor,
        PublicAttachment,
        SharedNoteData,
        SharedNoteDataColor,
        Success,
        SyncChange,
        SyncChangeOperation,
        Tag,
    )
    from .errors import BadRequestError, ConflictError, NotFoundError, TooManyRequestsError, UnauthorizedError
    from . import attachments, auth, collaboration, mcp, notes, search, settings, sharing, sync, tags, users
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .attachments import GetApiNotesIdAttachmentsRequestThumb
    from .client import AsyncFernApi, FernApi
    from .collaboration import DeleteApiNotesIdCollaboratorsRequestUserId, DeleteApiNotesIdCollaboratorsRequestUserIdOne
    from .environment import FernApiEnvironment
    from .notes import GetApiNotesRequestFilter
    from .settings import PostApiSettingsApiKeysResponse
    from .sharing import GetApiSharedTokenAttachmentAttachmentIdRequestThumb, PostApiNotesIdShareResponse
    from .users import GetApiUsersSearchResponseItem
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "ApiKey": ".types",
    "AsyncFernApi": ".client",
    "Attachment": ".types",
    "BadRequestError": ".errors",
    "Collaborator": ".types",
    "ConflictError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeleteApiNotesIdCollaboratorsRequestUserId": ".collaboration",
    "DeleteApiNotesIdCollaboratorsRequestUserIdOne": ".collaboration",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetApiNotesIdAttachmentsRequestThumb": ".attachments",
    "GetApiNotesRequestFilter": ".notes",
    "GetApiSharedTokenAttachmentAttachmentIdRequestThumb": ".sharing",
    "GetApiUsersSearchResponseItem": ".users",
    "NotFoundError": ".errors",
    "Note": ".types",
    "NoteColor": ".types",
    "NoteInput": ".types",
    "NoteInputColor": ".types",
    "PostApiNotesIdShareResponse": ".sharing",
    "PostApiSettingsApiKeysResponse": ".settings",
    "PublicAttachment": ".types",
    "SharedNoteData": ".types",
    "SharedNoteDataColor": ".types",
    "Success": ".types",
    "SyncChange": ".types",
    "SyncChangeOperation": ".types",
    "Tag": ".types",
    "TooManyRequestsError": ".errors",
    "UnauthorizedError": ".errors",
    "__version__": ".version",
    "attachments": ".attachments",
    "auth": ".auth",
    "collaboration": ".collaboration",
    "mcp": ".mcp",
    "notes": ".notes",
    "search": ".search",
    "settings": ".settings",
    "sharing": ".sharing",
    "sync": ".sync",
    "tags": ".tags",
    "users": ".users",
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
    "ApiKey",
    "AsyncFernApi",
    "Attachment",
    "BadRequestError",
    "Collaborator",
    "ConflictError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeleteApiNotesIdCollaboratorsRequestUserId",
    "DeleteApiNotesIdCollaboratorsRequestUserIdOne",
    "FernApi",
    "FernApiEnvironment",
    "GetApiNotesIdAttachmentsRequestThumb",
    "GetApiNotesRequestFilter",
    "GetApiSharedTokenAttachmentAttachmentIdRequestThumb",
    "GetApiUsersSearchResponseItem",
    "NotFoundError",
    "Note",
    "NoteColor",
    "NoteInput",
    "NoteInputColor",
    "PostApiNotesIdShareResponse",
    "PostApiSettingsApiKeysResponse",
    "PublicAttachment",
    "SharedNoteData",
    "SharedNoteDataColor",
    "Success",
    "SyncChange",
    "SyncChangeOperation",
    "Tag",
    "TooManyRequestsError",
    "UnauthorizedError",
    "__version__",
    "attachments",
    "auth",
    "collaboration",
    "mcp",
    "notes",
    "search",
    "settings",
    "sharing",
    "sync",
    "tags",
    "users",
]
