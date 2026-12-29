



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_alert_details import CreateAlertDetails
    from .create_alert_response import CreateAlertResponse
    from .create_alert_type import CreateAlertType
    from .delete_alert_response import DeleteAlertResponse
    from .list_alerts_response import ListAlertsResponse
    from .update_alert_response import UpdateAlertResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateAlertDetails": ".create_alert_details",
    "CreateAlertResponse": ".create_alert_response",
    "CreateAlertType": ".create_alert_type",
    "DeleteAlertResponse": ".delete_alert_response",
    "ListAlertsResponse": ".list_alerts_response",
    "UpdateAlertResponse": ".update_alert_response",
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
    "CreateAlertDetails",
    "CreateAlertResponse",
    "CreateAlertType",
    "DeleteAlertResponse",
    "ListAlertsResponse",
    "UpdateAlertResponse",
]
