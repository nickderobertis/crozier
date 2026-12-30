



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .post_api_invoke_request_workflow import PostApiInvokeRequestWorkflow
    from .post_api_invoke_response import PostApiInvokeResponse
    from .post_api_invoke_response_properties import PostApiInvokeResponseProperties
    from .post_api_invoke_response_properties_results import PostApiInvokeResponsePropertiesResults
    from .post_api_invoke_response_properties_status import PostApiInvokeResponsePropertiesStatus
    from .post_api_invoke_response_properties_thread_id import PostApiInvokeResponsePropertiesThreadId
_dynamic_imports: typing.Dict[str, str] = {
    "PostApiInvokeRequestWorkflow": ".post_api_invoke_request_workflow",
    "PostApiInvokeResponse": ".post_api_invoke_response",
    "PostApiInvokeResponseProperties": ".post_api_invoke_response_properties",
    "PostApiInvokeResponsePropertiesResults": ".post_api_invoke_response_properties_results",
    "PostApiInvokeResponsePropertiesStatus": ".post_api_invoke_response_properties_status",
    "PostApiInvokeResponsePropertiesThreadId": ".post_api_invoke_response_properties_thread_id",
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
    "PostApiInvokeRequestWorkflow",
    "PostApiInvokeResponse",
    "PostApiInvokeResponseProperties",
    "PostApiInvokeResponsePropertiesResults",
    "PostApiInvokeResponsePropertiesStatus",
    "PostApiInvokeResponsePropertiesThreadId",
]
