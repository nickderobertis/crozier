



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .compare_content_version_response import CompareContentVersionResponse
    from .create_content_version_response import CreateContentVersionResponse
    from .get_content_version_response import GetContentVersionResponse
    from .get_content_versions_response import GetContentVersionsResponse
    from .promote_content_version_response import PromoteContentVersionResponse
    from .save_content_version_response import SaveContentVersionResponse
    from .update_content_version_response import UpdateContentVersionResponse
    from .update_content_versions_response import UpdateContentVersionsResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CompareContentVersionResponse": ".compare_content_version_response",
    "CreateContentVersionResponse": ".create_content_version_response",
    "GetContentVersionResponse": ".get_content_version_response",
    "GetContentVersionsResponse": ".get_content_versions_response",
    "PromoteContentVersionResponse": ".promote_content_version_response",
    "SaveContentVersionResponse": ".save_content_version_response",
    "UpdateContentVersionResponse": ".update_content_version_response",
    "UpdateContentVersionsResponse": ".update_content_versions_response",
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
    "CompareContentVersionResponse",
    "CreateContentVersionResponse",
    "GetContentVersionResponse",
    "GetContentVersionsResponse",
    "PromoteContentVersionResponse",
    "SaveContentVersionResponse",
    "UpdateContentVersionResponse",
    "UpdateContentVersionsResponse",
]
