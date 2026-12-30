



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .alert import Alert
    from .alert_kind import AlertKind
    from .alert_rule import AlertRule
    from .alert_severity import AlertSeverity
    from .coordinates import Coordinates
    from .error import Error
    from .error_error import ErrorError
    from .id import Id
    from .location_id import LocationId
    from .post_values_request import PostValuesRequest
    from .record import Record
    from .value import Value
    from .value_metadata import ValueMetadata
    from .write_result import WriteResult
_dynamic_imports: typing.Dict[str, str] = {
    "Alert": ".alert",
    "AlertKind": ".alert_kind",
    "AlertRule": ".alert_rule",
    "AlertSeverity": ".alert_severity",
    "Coordinates": ".coordinates",
    "Error": ".error",
    "ErrorError": ".error_error",
    "Id": ".id",
    "LocationId": ".location_id",
    "PostValuesRequest": ".post_values_request",
    "Record": ".record",
    "Value": ".value",
    "ValueMetadata": ".value_metadata",
    "WriteResult": ".write_result",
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
    "Alert",
    "AlertKind",
    "AlertRule",
    "AlertSeverity",
    "Coordinates",
    "Error",
    "ErrorError",
    "Id",
    "LocationId",
    "PostValuesRequest",
    "Record",
    "Value",
    "ValueMetadata",
    "WriteResult",
]
