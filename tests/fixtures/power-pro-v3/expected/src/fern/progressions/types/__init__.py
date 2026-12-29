



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_progression_request_type import CreateProgressionRequestType
    from .delete_progressions_id_request_x_admin import DeleteProgressionsIdRequestXAdmin
    from .get_progressions_request_type import GetProgressionsRequestType
    from .post_progressions_request_x_admin import PostProgressionsRequestXAdmin
    from .put_progressions_id_request_x_admin import PutProgressionsIdRequestXAdmin
    from .update_progression_request_type import UpdateProgressionRequestType
_dynamic_imports: typing.Dict[str, str] = {
    "CreateProgressionRequestType": ".create_progression_request_type",
    "DeleteProgressionsIdRequestXAdmin": ".delete_progressions_id_request_x_admin",
    "GetProgressionsRequestType": ".get_progressions_request_type",
    "PostProgressionsRequestXAdmin": ".post_progressions_request_x_admin",
    "PutProgressionsIdRequestXAdmin": ".put_progressions_id_request_x_admin",
    "UpdateProgressionRequestType": ".update_progression_request_type",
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
    "CreateProgressionRequestType",
    "DeleteProgressionsIdRequestXAdmin",
    "GetProgressionsRequestType",
    "PostProgressionsRequestXAdmin",
    "PutProgressionsIdRequestXAdmin",
    "UpdateProgressionRequestType",
]
