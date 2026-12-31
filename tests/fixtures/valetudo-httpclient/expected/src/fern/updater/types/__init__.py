



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2updater_config_response import GetApiV2UpdaterConfigResponse
    from .get_api_v2updater_config_response_update_provider import GetApiV2UpdaterConfigResponseUpdateProvider
    from .get_api_v2updater_state_response import GetApiV2UpdaterStateResponse
    from .get_api_v2updater_state_response_five import GetApiV2UpdaterStateResponseFive
    from .get_api_v2updater_state_response_four import GetApiV2UpdaterStateResponseFour
    from .get_api_v2updater_state_response_one import GetApiV2UpdaterStateResponseOne
    from .get_api_v2updater_state_response_one_type import GetApiV2UpdaterStateResponseOneType
    from .get_api_v2updater_state_response_six import GetApiV2UpdaterStateResponseSix
    from .get_api_v2updater_state_response_three import GetApiV2UpdaterStateResponseThree
    from .get_api_v2updater_state_response_two import GetApiV2UpdaterStateResponseTwo
    from .put_api_v2updater_config_request_update_provider import PutApiV2UpdaterConfigRequestUpdateProvider
    from .put_api_v2updater_request_action import PutApiV2UpdaterRequestAction
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2UpdaterConfigResponse": ".get_api_v2updater_config_response",
    "GetApiV2UpdaterConfigResponseUpdateProvider": ".get_api_v2updater_config_response_update_provider",
    "GetApiV2UpdaterStateResponse": ".get_api_v2updater_state_response",
    "GetApiV2UpdaterStateResponseFive": ".get_api_v2updater_state_response_five",
    "GetApiV2UpdaterStateResponseFour": ".get_api_v2updater_state_response_four",
    "GetApiV2UpdaterStateResponseOne": ".get_api_v2updater_state_response_one",
    "GetApiV2UpdaterStateResponseOneType": ".get_api_v2updater_state_response_one_type",
    "GetApiV2UpdaterStateResponseSix": ".get_api_v2updater_state_response_six",
    "GetApiV2UpdaterStateResponseThree": ".get_api_v2updater_state_response_three",
    "GetApiV2UpdaterStateResponseTwo": ".get_api_v2updater_state_response_two",
    "PutApiV2UpdaterConfigRequestUpdateProvider": ".put_api_v2updater_config_request_update_provider",
    "PutApiV2UpdaterRequestAction": ".put_api_v2updater_request_action",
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
    "GetApiV2UpdaterConfigResponse",
    "GetApiV2UpdaterConfigResponseUpdateProvider",
    "GetApiV2UpdaterStateResponse",
    "GetApiV2UpdaterStateResponseFive",
    "GetApiV2UpdaterStateResponseFour",
    "GetApiV2UpdaterStateResponseOne",
    "GetApiV2UpdaterStateResponseOneType",
    "GetApiV2UpdaterStateResponseSix",
    "GetApiV2UpdaterStateResponseThree",
    "GetApiV2UpdaterStateResponseTwo",
    "PutApiV2UpdaterConfigRequestUpdateProvider",
    "PutApiV2UpdaterRequestAction",
]
