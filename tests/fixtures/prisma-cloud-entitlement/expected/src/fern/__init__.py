



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AccountGroupCriteria,
        AccountGroupMetadataViewModel,
        AccountGroupModel,
        AccountGroupPage,
        AccountGroupV1,
        AccountGroupV1Page,
        AccountGroupViewModel,
        AssetGroup,
        CloudAccountInfo,
        Collection,
        CustomAlertRule,
        CustomerSupportFilter,
        Entity,
        EntityType,
        ErrorDetails,
        JsonNode,
        OnboardRequest,
        PrismaCollectionView,
        ResourceListModel,
        ResourceListNames,
        ResourceListType,
        SpringErrorResponse,
    )
    from .errors import BadRequestError, ClientRequestError, ForbiddenError, TooManyRequestsError
    from . import collections
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AccountGroupCriteria": ".types",
    "AccountGroupMetadataViewModel": ".types",
    "AccountGroupModel": ".types",
    "AccountGroupPage": ".types",
    "AccountGroupV1": ".types",
    "AccountGroupV1Page": ".types",
    "AccountGroupViewModel": ".types",
    "AssetGroup": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ClientRequestError": ".errors",
    "CloudAccountInfo": ".types",
    "Collection": ".types",
    "CustomAlertRule": ".types",
    "CustomerSupportFilter": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Entity": ".types",
    "EntityType": ".types",
    "ErrorDetails": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "JsonNode": ".types",
    "OnboardRequest": ".types",
    "PrismaCollectionView": ".types",
    "ResourceListModel": ".types",
    "ResourceListNames": ".types",
    "ResourceListType": ".types",
    "SpringErrorResponse": ".types",
    "TooManyRequestsError": ".errors",
    "__version__": ".version",
    "collections": ".collections",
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
    "AccountGroupCriteria",
    "AccountGroupMetadataViewModel",
    "AccountGroupModel",
    "AccountGroupPage",
    "AccountGroupV1",
    "AccountGroupV1Page",
    "AccountGroupViewModel",
    "AssetGroup",
    "AsyncFernApi",
    "BadRequestError",
    "ClientRequestError",
    "CloudAccountInfo",
    "Collection",
    "CustomAlertRule",
    "CustomerSupportFilter",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Entity",
    "EntityType",
    "ErrorDetails",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "JsonNode",
    "OnboardRequest",
    "PrismaCollectionView",
    "ResourceListModel",
    "ResourceListNames",
    "ResourceListType",
    "SpringErrorResponse",
    "TooManyRequestsError",
    "__version__",
    "collections",
]
