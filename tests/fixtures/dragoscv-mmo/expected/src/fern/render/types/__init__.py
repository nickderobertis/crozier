



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .render_list_response import RenderListResponse
    from .render_start_request_format import RenderStartRequestFormat
    from .render_start_request_mode import RenderStartRequestMode
    from .render_start_response import RenderStartResponse
    from .render_start_response_format import RenderStartResponseFormat
    from .render_start_response_mode import RenderStartResponseMode
    from .render_upload_response import RenderUploadResponse
_dynamic_imports: typing.Dict[str, str] = {
    "RenderListResponse": ".render_list_response",
    "RenderStartRequestFormat": ".render_start_request_format",
    "RenderStartRequestMode": ".render_start_request_mode",
    "RenderStartResponse": ".render_start_response",
    "RenderStartResponseFormat": ".render_start_response_format",
    "RenderStartResponseMode": ".render_start_response_mode",
    "RenderUploadResponse": ".render_upload_response",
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
    "RenderListResponse",
    "RenderStartRequestFormat",
    "RenderStartRequestMode",
    "RenderStartResponse",
    "RenderStartResponseFormat",
    "RenderStartResponseMode",
    "RenderUploadResponse",
]
