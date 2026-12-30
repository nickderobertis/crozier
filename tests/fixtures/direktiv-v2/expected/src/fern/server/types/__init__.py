



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2status_response import GetApiV2StatusResponse
    from .get_api_v2status_response_data import GetApiV2StatusResponseData
    from .post_api_v2jx_response import PostApiV2JxResponse
    from .post_api_v2jx_response_data import PostApiV2JxResponseData
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2StatusResponse": ".get_api_v2status_response",
    "GetApiV2StatusResponseData": ".get_api_v2status_response_data",
    "PostApiV2JxResponse": ".post_api_v2jx_response",
    "PostApiV2JxResponseData": ".post_api_v2jx_response_data",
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


__all__ = ["GetApiV2StatusResponse", "GetApiV2StatusResponseData", "PostApiV2JxResponse", "PostApiV2JxResponseData"]
