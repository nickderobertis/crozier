



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .media_home_request_force import MediaHomeRequestForce
    from .media_list_plays_response import MediaListPlaysResponse
    from .media_put_progress_request_body import MediaPutProgressRequestBody
    from .media_put_progress_response import MediaPutProgressResponse
    from .media_put_progress_response_entries import MediaPutProgressResponseEntries
    from .media_put_progress_response_entry import MediaPutProgressResponseEntry
    from .media_record_play_response import MediaRecordPlayResponse
_dynamic_imports: typing.Dict[str, str] = {
    "MediaHomeRequestForce": ".media_home_request_force",
    "MediaListPlaysResponse": ".media_list_plays_response",
    "MediaPutProgressRequestBody": ".media_put_progress_request_body",
    "MediaPutProgressResponse": ".media_put_progress_response",
    "MediaPutProgressResponseEntries": ".media_put_progress_response_entries",
    "MediaPutProgressResponseEntry": ".media_put_progress_response_entry",
    "MediaRecordPlayResponse": ".media_record_play_response",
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
    "MediaHomeRequestForce",
    "MediaListPlaysResponse",
    "MediaPutProgressRequestBody",
    "MediaPutProgressResponse",
    "MediaPutProgressResponseEntries",
    "MediaPutProgressResponseEntry",
    "MediaRecordPlayResponse",
]
