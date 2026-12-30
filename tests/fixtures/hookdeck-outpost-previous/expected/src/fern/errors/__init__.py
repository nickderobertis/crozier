



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_gateway_error import BadGatewayError
    from .bad_request_error import BadRequestError
    from .conflict_error import ConflictError
    from .content_too_large_error import ContentTooLargeError
    from .forbidden_error import ForbiddenError
    from .gateway_timeout_error import GatewayTimeoutError
    from .http_version_not_supported_error import HttpVersionNotSupportedError
    from .insufficient_storage_error import InsufficientStorageError
    from .internal_server_error import InternalServerError
    from .loop_detected_error import LoopDetectedError
    from .network_authentication_required_error import NetworkAuthenticationRequiredError
    from .not_extended_error import NotExtendedError
    from .not_found_error import NotFoundError
    from .not_implemented_error import NotImplementedError
    from .proxy_authentication_required_error import ProxyAuthenticationRequiredError
    from .request_header_fields_too_large_error import RequestHeaderFieldsTooLargeError
    from .request_timeout_error import RequestTimeoutError
    from .service_unavailable_error import ServiceUnavailableError
    from .too_many_requests_error import TooManyRequestsError
    from .unauthorized_error import UnauthorizedError
    from .unprocessable_entity_error import UnprocessableEntityError
    from .unsupported_media_type_error import UnsupportedMediaTypeError
    from .uri_too_long_error import UriTooLongError
    from .variant_also_negotiates_error import VariantAlsoNegotiatesError
_dynamic_imports: typing.Dict[str, str] = {
    "BadGatewayError": ".bad_gateway_error",
    "BadRequestError": ".bad_request_error",
    "ConflictError": ".conflict_error",
    "ContentTooLargeError": ".content_too_large_error",
    "ForbiddenError": ".forbidden_error",
    "GatewayTimeoutError": ".gateway_timeout_error",
    "HttpVersionNotSupportedError": ".http_version_not_supported_error",
    "InsufficientStorageError": ".insufficient_storage_error",
    "InternalServerError": ".internal_server_error",
    "LoopDetectedError": ".loop_detected_error",
    "NetworkAuthenticationRequiredError": ".network_authentication_required_error",
    "NotExtendedError": ".not_extended_error",
    "NotFoundError": ".not_found_error",
    "NotImplementedError": ".not_implemented_error",
    "ProxyAuthenticationRequiredError": ".proxy_authentication_required_error",
    "RequestHeaderFieldsTooLargeError": ".request_header_fields_too_large_error",
    "RequestTimeoutError": ".request_timeout_error",
    "ServiceUnavailableError": ".service_unavailable_error",
    "TooManyRequestsError": ".too_many_requests_error",
    "UnauthorizedError": ".unauthorized_error",
    "UnprocessableEntityError": ".unprocessable_entity_error",
    "UnsupportedMediaTypeError": ".unsupported_media_type_error",
    "UriTooLongError": ".uri_too_long_error",
    "VariantAlsoNegotiatesError": ".variant_also_negotiates_error",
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
    "BadGatewayError",
    "BadRequestError",
    "ConflictError",
    "ContentTooLargeError",
    "ForbiddenError",
    "GatewayTimeoutError",
    "HttpVersionNotSupportedError",
    "InsufficientStorageError",
    "InternalServerError",
    "LoopDetectedError",
    "NetworkAuthenticationRequiredError",
    "NotExtendedError",
    "NotFoundError",
    "NotImplementedError",
    "ProxyAuthenticationRequiredError",
    "RequestHeaderFieldsTooLargeError",
    "RequestTimeoutError",
    "ServiceUnavailableError",
    "TooManyRequestsError",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "UnsupportedMediaTypeError",
    "UriTooLongError",
    "VariantAlsoNegotiatesError",
]
