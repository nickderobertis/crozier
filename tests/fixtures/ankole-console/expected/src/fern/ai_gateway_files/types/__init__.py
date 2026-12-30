



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .ankole_web_ai_gateway_files_controller_create_request_expires_after import (
        AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter,
    )
    from .ankole_web_ai_gateway_files_controller_create_request_expires_after_anchor import (
        AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor,
    )
    from .ankole_web_ai_gateway_files_controller_create_request_purpose import (
        AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
    )
    from .ankole_web_ai_gateway_files_controller_create_response import AnkoleWebAiGatewayFilesControllerCreateResponse
    from .ankole_web_ai_gateway_files_controller_create_response_object import (
        AnkoleWebAiGatewayFilesControllerCreateResponseObject,
    )
    from .ankole_web_ai_gateway_files_controller_create_response_purpose import (
        AnkoleWebAiGatewayFilesControllerCreateResponsePurpose,
    )
    from .ankole_web_ai_gateway_files_controller_create_response_status import (
        AnkoleWebAiGatewayFilesControllerCreateResponseStatus,
    )
    from .ankole_web_ai_gateway_files_controller_delete_response import AnkoleWebAiGatewayFilesControllerDeleteResponse
    from .ankole_web_ai_gateway_files_controller_delete_response_object import (
        AnkoleWebAiGatewayFilesControllerDeleteResponseObject,
    )
    from .ankole_web_ai_gateway_files_controller_index_request_order import (
        AnkoleWebAiGatewayFilesControllerIndexRequestOrder,
    )
    from .ankole_web_ai_gateway_files_controller_index_request_purpose import (
        AnkoleWebAiGatewayFilesControllerIndexRequestPurpose,
    )
    from .ankole_web_ai_gateway_files_controller_index_response import AnkoleWebAiGatewayFilesControllerIndexResponse
    from .ankole_web_ai_gateway_files_controller_index_response_data_item import (
        AnkoleWebAiGatewayFilesControllerIndexResponseDataItem,
    )
    from .ankole_web_ai_gateway_files_controller_index_response_data_item_object import (
        AnkoleWebAiGatewayFilesControllerIndexResponseDataItemObject,
    )
    from .ankole_web_ai_gateway_files_controller_index_response_data_item_purpose import (
        AnkoleWebAiGatewayFilesControllerIndexResponseDataItemPurpose,
    )
    from .ankole_web_ai_gateway_files_controller_index_response_data_item_status import (
        AnkoleWebAiGatewayFilesControllerIndexResponseDataItemStatus,
    )
    from .ankole_web_ai_gateway_files_controller_index_response_object import (
        AnkoleWebAiGatewayFilesControllerIndexResponseObject,
    )
    from .ankole_web_ai_gateway_files_controller_show_response import AnkoleWebAiGatewayFilesControllerShowResponse
    from .ankole_web_ai_gateway_files_controller_show_response_object import (
        AnkoleWebAiGatewayFilesControllerShowResponseObject,
    )
    from .ankole_web_ai_gateway_files_controller_show_response_purpose import (
        AnkoleWebAiGatewayFilesControllerShowResponsePurpose,
    )
    from .ankole_web_ai_gateway_files_controller_show_response_status import (
        AnkoleWebAiGatewayFilesControllerShowResponseStatus,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter": ".ankole_web_ai_gateway_files_controller_create_request_expires_after",
    "AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor": ".ankole_web_ai_gateway_files_controller_create_request_expires_after_anchor",
    "AnkoleWebAiGatewayFilesControllerCreateRequestPurpose": ".ankole_web_ai_gateway_files_controller_create_request_purpose",
    "AnkoleWebAiGatewayFilesControllerCreateResponse": ".ankole_web_ai_gateway_files_controller_create_response",
    "AnkoleWebAiGatewayFilesControllerCreateResponseObject": ".ankole_web_ai_gateway_files_controller_create_response_object",
    "AnkoleWebAiGatewayFilesControllerCreateResponsePurpose": ".ankole_web_ai_gateway_files_controller_create_response_purpose",
    "AnkoleWebAiGatewayFilesControllerCreateResponseStatus": ".ankole_web_ai_gateway_files_controller_create_response_status",
    "AnkoleWebAiGatewayFilesControllerDeleteResponse": ".ankole_web_ai_gateway_files_controller_delete_response",
    "AnkoleWebAiGatewayFilesControllerDeleteResponseObject": ".ankole_web_ai_gateway_files_controller_delete_response_object",
    "AnkoleWebAiGatewayFilesControllerIndexRequestOrder": ".ankole_web_ai_gateway_files_controller_index_request_order",
    "AnkoleWebAiGatewayFilesControllerIndexRequestPurpose": ".ankole_web_ai_gateway_files_controller_index_request_purpose",
    "AnkoleWebAiGatewayFilesControllerIndexResponse": ".ankole_web_ai_gateway_files_controller_index_response",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItem": ".ankole_web_ai_gateway_files_controller_index_response_data_item",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemObject": ".ankole_web_ai_gateway_files_controller_index_response_data_item_object",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemPurpose": ".ankole_web_ai_gateway_files_controller_index_response_data_item_purpose",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemStatus": ".ankole_web_ai_gateway_files_controller_index_response_data_item_status",
    "AnkoleWebAiGatewayFilesControllerIndexResponseObject": ".ankole_web_ai_gateway_files_controller_index_response_object",
    "AnkoleWebAiGatewayFilesControllerShowResponse": ".ankole_web_ai_gateway_files_controller_show_response",
    "AnkoleWebAiGatewayFilesControllerShowResponseObject": ".ankole_web_ai_gateway_files_controller_show_response_object",
    "AnkoleWebAiGatewayFilesControllerShowResponsePurpose": ".ankole_web_ai_gateway_files_controller_show_response_purpose",
    "AnkoleWebAiGatewayFilesControllerShowResponseStatus": ".ankole_web_ai_gateway_files_controller_show_response_status",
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
    "AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter",
    "AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor",
    "AnkoleWebAiGatewayFilesControllerCreateRequestPurpose",
    "AnkoleWebAiGatewayFilesControllerCreateResponse",
    "AnkoleWebAiGatewayFilesControllerCreateResponseObject",
    "AnkoleWebAiGatewayFilesControllerCreateResponsePurpose",
    "AnkoleWebAiGatewayFilesControllerCreateResponseStatus",
    "AnkoleWebAiGatewayFilesControllerDeleteResponse",
    "AnkoleWebAiGatewayFilesControllerDeleteResponseObject",
    "AnkoleWebAiGatewayFilesControllerIndexRequestOrder",
    "AnkoleWebAiGatewayFilesControllerIndexRequestPurpose",
    "AnkoleWebAiGatewayFilesControllerIndexResponse",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItem",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemObject",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemPurpose",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemStatus",
    "AnkoleWebAiGatewayFilesControllerIndexResponseObject",
    "AnkoleWebAiGatewayFilesControllerShowResponse",
    "AnkoleWebAiGatewayFilesControllerShowResponseObject",
    "AnkoleWebAiGatewayFilesControllerShowResponsePurpose",
    "AnkoleWebAiGatewayFilesControllerShowResponseStatus",
]
