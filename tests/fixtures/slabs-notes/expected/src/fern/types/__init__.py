



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .api_key import ApiKey
    from .attachment import Attachment
    from .collaborator import Collaborator
    from .note import Note
    from .note_color import NoteColor
    from .note_input import NoteInput
    from .note_input_color import NoteInputColor
    from .public_attachment import PublicAttachment
    from .shared_note_data import SharedNoteData
    from .shared_note_data_color import SharedNoteDataColor
    from .success import Success
    from .sync_change import SyncChange
    from .sync_change_operation import SyncChangeOperation
    from .tag import Tag
_dynamic_imports: typing.Dict[str, str] = {
    "ApiKey": ".api_key",
    "Attachment": ".attachment",
    "Collaborator": ".collaborator",
    "Note": ".note",
    "NoteColor": ".note_color",
    "NoteInput": ".note_input",
    "NoteInputColor": ".note_input_color",
    "PublicAttachment": ".public_attachment",
    "SharedNoteData": ".shared_note_data",
    "SharedNoteDataColor": ".shared_note_data_color",
    "Success": ".success",
    "SyncChange": ".sync_change",
    "SyncChangeOperation": ".sync_change_operation",
    "Tag": ".tag",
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
    "Attachment",
    "Collaborator",
    "Note",
    "NoteColor",
    "NoteInput",
    "NoteInputColor",
    "PublicAttachment",
    "SharedNoteData",
    "SharedNoteDataColor",
    "Success",
    "SyncChange",
    "SyncChangeOperation",
    "Tag",
]
