



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2timers_id_response import GetApiV2TimersIdResponse
    from .get_api_v2timers_id_response_action import GetApiV2TimersIdResponseAction
    from .get_api_v2timers_id_response_action_params import GetApiV2TimersIdResponseActionParams
    from .get_api_v2timers_id_response_action_type import GetApiV2TimersIdResponseActionType
    from .get_api_v2timers_id_response_pre_actions_item import GetApiV2TimersIdResponsePreActionsItem
    from .get_api_v2timers_id_response_pre_actions_item_params import GetApiV2TimersIdResponsePreActionsItemParams
    from .get_api_v2timers_id_response_pre_actions_item_type import GetApiV2TimersIdResponsePreActionsItemType
    from .get_api_v2timers_properties_response import GetApiV2TimersPropertiesResponse
    from .get_api_v2timers_properties_response_supported_actions_item import (
        GetApiV2TimersPropertiesResponseSupportedActionsItem,
    )
    from .get_api_v2timers_properties_response_supported_pre_actions_item import (
        GetApiV2TimersPropertiesResponseSupportedPreActionsItem,
    )
    from .post_api_v2timers_request_action import PostApiV2TimersRequestAction
    from .post_api_v2timers_request_action_params import PostApiV2TimersRequestActionParams
    from .post_api_v2timers_request_action_type import PostApiV2TimersRequestActionType
    from .post_api_v2timers_request_pre_actions_item import PostApiV2TimersRequestPreActionsItem
    from .post_api_v2timers_request_pre_actions_item_params import PostApiV2TimersRequestPreActionsItemParams
    from .post_api_v2timers_request_pre_actions_item_type import PostApiV2TimersRequestPreActionsItemType
    from .put_api_v2timers_id_action_request_action import PutApiV2TimersIdActionRequestAction
    from .put_api_v2timers_id_request_action import PutApiV2TimersIdRequestAction
    from .put_api_v2timers_id_request_action_params import PutApiV2TimersIdRequestActionParams
    from .put_api_v2timers_id_request_action_type import PutApiV2TimersIdRequestActionType
    from .put_api_v2timers_id_request_pre_actions_item import PutApiV2TimersIdRequestPreActionsItem
    from .put_api_v2timers_id_request_pre_actions_item_params import PutApiV2TimersIdRequestPreActionsItemParams
    from .put_api_v2timers_id_request_pre_actions_item_type import PutApiV2TimersIdRequestPreActionsItemType
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2TimersIdResponse": ".get_api_v2timers_id_response",
    "GetApiV2TimersIdResponseAction": ".get_api_v2timers_id_response_action",
    "GetApiV2TimersIdResponseActionParams": ".get_api_v2timers_id_response_action_params",
    "GetApiV2TimersIdResponseActionType": ".get_api_v2timers_id_response_action_type",
    "GetApiV2TimersIdResponsePreActionsItem": ".get_api_v2timers_id_response_pre_actions_item",
    "GetApiV2TimersIdResponsePreActionsItemParams": ".get_api_v2timers_id_response_pre_actions_item_params",
    "GetApiV2TimersIdResponsePreActionsItemType": ".get_api_v2timers_id_response_pre_actions_item_type",
    "GetApiV2TimersPropertiesResponse": ".get_api_v2timers_properties_response",
    "GetApiV2TimersPropertiesResponseSupportedActionsItem": ".get_api_v2timers_properties_response_supported_actions_item",
    "GetApiV2TimersPropertiesResponseSupportedPreActionsItem": ".get_api_v2timers_properties_response_supported_pre_actions_item",
    "PostApiV2TimersRequestAction": ".post_api_v2timers_request_action",
    "PostApiV2TimersRequestActionParams": ".post_api_v2timers_request_action_params",
    "PostApiV2TimersRequestActionType": ".post_api_v2timers_request_action_type",
    "PostApiV2TimersRequestPreActionsItem": ".post_api_v2timers_request_pre_actions_item",
    "PostApiV2TimersRequestPreActionsItemParams": ".post_api_v2timers_request_pre_actions_item_params",
    "PostApiV2TimersRequestPreActionsItemType": ".post_api_v2timers_request_pre_actions_item_type",
    "PutApiV2TimersIdActionRequestAction": ".put_api_v2timers_id_action_request_action",
    "PutApiV2TimersIdRequestAction": ".put_api_v2timers_id_request_action",
    "PutApiV2TimersIdRequestActionParams": ".put_api_v2timers_id_request_action_params",
    "PutApiV2TimersIdRequestActionType": ".put_api_v2timers_id_request_action_type",
    "PutApiV2TimersIdRequestPreActionsItem": ".put_api_v2timers_id_request_pre_actions_item",
    "PutApiV2TimersIdRequestPreActionsItemParams": ".put_api_v2timers_id_request_pre_actions_item_params",
    "PutApiV2TimersIdRequestPreActionsItemType": ".put_api_v2timers_id_request_pre_actions_item_type",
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
    "GetApiV2TimersIdResponse",
    "GetApiV2TimersIdResponseAction",
    "GetApiV2TimersIdResponseActionParams",
    "GetApiV2TimersIdResponseActionType",
    "GetApiV2TimersIdResponsePreActionsItem",
    "GetApiV2TimersIdResponsePreActionsItemParams",
    "GetApiV2TimersIdResponsePreActionsItemType",
    "GetApiV2TimersPropertiesResponse",
    "GetApiV2TimersPropertiesResponseSupportedActionsItem",
    "GetApiV2TimersPropertiesResponseSupportedPreActionsItem",
    "PostApiV2TimersRequestAction",
    "PostApiV2TimersRequestActionParams",
    "PostApiV2TimersRequestActionType",
    "PostApiV2TimersRequestPreActionsItem",
    "PostApiV2TimersRequestPreActionsItemParams",
    "PostApiV2TimersRequestPreActionsItemType",
    "PutApiV2TimersIdActionRequestAction",
    "PutApiV2TimersIdRequestAction",
    "PutApiV2TimersIdRequestActionParams",
    "PutApiV2TimersIdRequestActionType",
    "PutApiV2TimersIdRequestPreActionsItem",
    "PutApiV2TimersIdRequestPreActionsItemParams",
    "PutApiV2TimersIdRequestPreActionsItemType",
]
