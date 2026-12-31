



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .check_access_response import CheckAccessResponse
    from .end_gate_sessions_response import EndGateSessionsResponse
    from .mint_access_pass_response import MintAccessPassResponse
    from .open_by_password_response import OpenByPasswordResponse
    from .redeem_access_pass_request_kind import RedeemAccessPassRequestKind
    from .redeem_access_pass_response import RedeemAccessPassResponse
    from .repository_event_pusher import RepositoryEventPusher
    from .repository_event_updates_item import RepositoryEventUpdatesItem
_dynamic_imports: typing.Dict[str, str] = {
    "CheckAccessResponse": ".check_access_response",
    "EndGateSessionsResponse": ".end_gate_sessions_response",
    "MintAccessPassResponse": ".mint_access_pass_response",
    "OpenByPasswordResponse": ".open_by_password_response",
    "RedeemAccessPassRequestKind": ".redeem_access_pass_request_kind",
    "RedeemAccessPassResponse": ".redeem_access_pass_response",
    "RepositoryEventPusher": ".repository_event_pusher",
    "RepositoryEventUpdatesItem": ".repository_event_updates_item",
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
    "CheckAccessResponse",
    "EndGateSessionsResponse",
    "MintAccessPassResponse",
    "OpenByPasswordResponse",
    "RedeemAccessPassRequestKind",
    "RedeemAccessPassResponse",
    "RepositoryEventPusher",
    "RepositoryEventUpdatesItem",
]
