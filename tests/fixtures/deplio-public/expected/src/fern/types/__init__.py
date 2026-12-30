



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .deplio_error import DeplioError
    from .deplio_warning import DeplioWarning
    from .error_response import ErrorResponse
    from .get_q_messages_response import GetQMessagesResponse
    from .http_method import HttpMethod
    from .post_q_messages_response import PostQMessagesResponse
    from .q_message import QMessage
    from .q_request_with_responses import QRequestWithResponses
    from .q_response import QResponse
    from .versions import Versions
_dynamic_imports: typing.Dict[str, str] = {
    "DeplioError": ".deplio_error",
    "DeplioWarning": ".deplio_warning",
    "ErrorResponse": ".error_response",
    "GetQMessagesResponse": ".get_q_messages_response",
    "HttpMethod": ".http_method",
    "PostQMessagesResponse": ".post_q_messages_response",
    "QMessage": ".q_message",
    "QRequestWithResponses": ".q_request_with_responses",
    "QResponse": ".q_response",
    "Versions": ".versions",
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
    "DeplioError",
    "DeplioWarning",
    "ErrorResponse",
    "GetQMessagesResponse",
    "HttpMethod",
    "PostQMessagesResponse",
    "QMessage",
    "QRequestWithResponses",
    "QResponse",
    "Versions",
]
