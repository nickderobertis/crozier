



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .signal_binding_update_request_group_message_mode import SignalBindingUpdateRequestGroupMessageMode
    from .signal_binding_update_request_unmatched_sender_policy import SignalBindingUpdateRequestUnmatchedSenderPolicy
    from .signal_binding_write_request_group_message_mode import SignalBindingWriteRequestGroupMessageMode
    from .signal_binding_write_request_unmatched_sender_policy import SignalBindingWriteRequestUnmatchedSenderPolicy
_dynamic_imports: typing.Dict[str, str] = {
    "SignalBindingUpdateRequestGroupMessageMode": ".signal_binding_update_request_group_message_mode",
    "SignalBindingUpdateRequestUnmatchedSenderPolicy": ".signal_binding_update_request_unmatched_sender_policy",
    "SignalBindingWriteRequestGroupMessageMode": ".signal_binding_write_request_group_message_mode",
    "SignalBindingWriteRequestUnmatchedSenderPolicy": ".signal_binding_write_request_unmatched_sender_policy",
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
    "SignalBindingUpdateRequestGroupMessageMode",
    "SignalBindingUpdateRequestUnmatchedSenderPolicy",
    "SignalBindingWriteRequestGroupMessageMode",
    "SignalBindingWriteRequestUnmatchedSenderPolicy",
]
