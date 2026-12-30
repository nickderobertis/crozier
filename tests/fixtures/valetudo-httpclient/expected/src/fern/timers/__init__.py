



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetApiV2TimersIdResponse,
        GetApiV2TimersIdResponseAction,
        GetApiV2TimersIdResponseActionParams,
        GetApiV2TimersIdResponseActionType,
        GetApiV2TimersIdResponsePreActionsItem,
        GetApiV2TimersIdResponsePreActionsItemParams,
        GetApiV2TimersIdResponsePreActionsItemType,
        GetApiV2TimersPropertiesResponse,
        GetApiV2TimersPropertiesResponseSupportedActionsItem,
        GetApiV2TimersPropertiesResponseSupportedPreActionsItem,
        PostApiV2TimersRequestAction,
        PostApiV2TimersRequestActionParams,
        PostApiV2TimersRequestActionType,
        PostApiV2TimersRequestPreActionsItem,
        PostApiV2TimersRequestPreActionsItemParams,
        PostApiV2TimersRequestPreActionsItemType,
        PutApiV2TimersIdActionRequestAction,
        PutApiV2TimersIdRequestAction,
        PutApiV2TimersIdRequestActionParams,
        PutApiV2TimersIdRequestActionType,
        PutApiV2TimersIdRequestPreActionsItem,
        PutApiV2TimersIdRequestPreActionsItemParams,
        PutApiV2TimersIdRequestPreActionsItemType,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2TimersIdResponse": ".types",
    "GetApiV2TimersIdResponseAction": ".types",
    "GetApiV2TimersIdResponseActionParams": ".types",
    "GetApiV2TimersIdResponseActionType": ".types",
    "GetApiV2TimersIdResponsePreActionsItem": ".types",
    "GetApiV2TimersIdResponsePreActionsItemParams": ".types",
    "GetApiV2TimersIdResponsePreActionsItemType": ".types",
    "GetApiV2TimersPropertiesResponse": ".types",
    "GetApiV2TimersPropertiesResponseSupportedActionsItem": ".types",
    "GetApiV2TimersPropertiesResponseSupportedPreActionsItem": ".types",
    "PostApiV2TimersRequestAction": ".types",
    "PostApiV2TimersRequestActionParams": ".types",
    "PostApiV2TimersRequestActionType": ".types",
    "PostApiV2TimersRequestPreActionsItem": ".types",
    "PostApiV2TimersRequestPreActionsItemParams": ".types",
    "PostApiV2TimersRequestPreActionsItemType": ".types",
    "PutApiV2TimersIdActionRequestAction": ".types",
    "PutApiV2TimersIdRequestAction": ".types",
    "PutApiV2TimersIdRequestActionParams": ".types",
    "PutApiV2TimersIdRequestActionType": ".types",
    "PutApiV2TimersIdRequestPreActionsItem": ".types",
    "PutApiV2TimersIdRequestPreActionsItemParams": ".types",
    "PutApiV2TimersIdRequestPreActionsItemType": ".types",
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
