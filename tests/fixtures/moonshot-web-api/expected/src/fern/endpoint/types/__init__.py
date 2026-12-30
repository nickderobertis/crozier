



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_new_endpoint_api_v1llm_endpoints_post_response import AddNewEndpointApiV1LlmEndpointsPostResponse
    from .delete_endpoint_api_v1llm_endpoints_endpoint_id_delete_response import (
        DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse,
    )
    from .update_endpoint_api_v1llm_endpoints_endpoint_id_put_response import (
        UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AddNewEndpointApiV1LlmEndpointsPostResponse": ".add_new_endpoint_api_v1llm_endpoints_post_response",
    "DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse": ".delete_endpoint_api_v1llm_endpoints_endpoint_id_delete_response",
    "UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse": ".update_endpoint_api_v1llm_endpoints_endpoint_id_put_response",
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
    "AddNewEndpointApiV1LlmEndpointsPostResponse",
    "DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse",
    "UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse",
]
