



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_all_response import GetAllResponse
    from .get_all_response_status import GetAllResponseStatus
    from .get_many_request_txn_query import GetManyRequestTxnQuery
    from .get_many_request_txn_query_networks import GetManyRequestTxnQueryNetworks
    from .get_many_response import GetManyResponse
    from .get_many_response_status import GetManyResponseStatus
    from .send_response import SendResponse
    from .send_response_signature import SendResponseSignature
    from .send_response_status import SendResponseStatus
_dynamic_imports: typing.Dict[str, str] = {
    "GetAllResponse": ".get_all_response",
    "GetAllResponseStatus": ".get_all_response_status",
    "GetManyRequestTxnQuery": ".get_many_request_txn_query",
    "GetManyRequestTxnQueryNetworks": ".get_many_request_txn_query_networks",
    "GetManyResponse": ".get_many_response",
    "GetManyResponseStatus": ".get_many_response_status",
    "SendResponse": ".send_response",
    "SendResponseSignature": ".send_response_signature",
    "SendResponseStatus": ".send_response_status",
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
    "GetAllResponse",
    "GetAllResponseStatus",
    "GetManyRequestTxnQuery",
    "GetManyRequestTxnQueryNetworks",
    "GetManyResponse",
    "GetManyResponseStatus",
    "SendResponse",
    "SendResponseSignature",
    "SendResponseStatus",
]
