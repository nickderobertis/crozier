



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2ntpclient_config_response import GetApiV2NtpclientConfigResponse
    from .get_api_v2ntpclient_status_response import GetApiV2NtpclientStatusResponse
    from .get_api_v2ntpclient_status_response_state import GetApiV2NtpclientStatusResponseState
    from .get_api_v2ntpclient_status_response_state_one import GetApiV2NtpclientStatusResponseStateOne
    from .get_api_v2ntpclient_status_response_state_three import GetApiV2NtpclientStatusResponseStateThree
    from .get_api_v2ntpclient_status_response_state_two import GetApiV2NtpclientStatusResponseStateTwo
    from .get_api_v2ntpclient_status_response_state_two_type import GetApiV2NtpclientStatusResponseStateTwoType
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NtpclientConfigResponse": ".get_api_v2ntpclient_config_response",
    "GetApiV2NtpclientStatusResponse": ".get_api_v2ntpclient_status_response",
    "GetApiV2NtpclientStatusResponseState": ".get_api_v2ntpclient_status_response_state",
    "GetApiV2NtpclientStatusResponseStateOne": ".get_api_v2ntpclient_status_response_state_one",
    "GetApiV2NtpclientStatusResponseStateThree": ".get_api_v2ntpclient_status_response_state_three",
    "GetApiV2NtpclientStatusResponseStateTwo": ".get_api_v2ntpclient_status_response_state_two",
    "GetApiV2NtpclientStatusResponseStateTwoType": ".get_api_v2ntpclient_status_response_state_two_type",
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
    "GetApiV2NtpclientConfigResponse",
    "GetApiV2NtpclientStatusResponse",
    "GetApiV2NtpclientStatusResponseState",
    "GetApiV2NtpclientStatusResponseStateOne",
    "GetApiV2NtpclientStatusResponseStateThree",
    "GetApiV2NtpclientStatusResponseStateTwo",
    "GetApiV2NtpclientStatusResponseStateTwoType",
]
