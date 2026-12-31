



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AuctionId,
        AuctionStatus,
        CurrencyName,
        Email,
        FeedbackId,
        FeedbackPreview,
        FeedbackWithUsername,
        Gacha,
        GachaAttributes,
        GachaId,
        GachaRarity,
        GachaStat,
        GetUserHistory200Response,
        HistoryListBundle,
        HistoryListBundleInner,
        HistoryListIngame,
        HistoryListIngameInner,
        ItemId,
        Log,
        LogLevel,
        Pool,
        PoolId,
        Roles,
        UserFull,
        UserId,
        Username,
    )
    from .errors import (
        BadRequestError,
        ConflictError,
        ExpectationFailedError,
        ForbiddenError,
        NotAcceptableError,
        NotFoundError,
        PreconditionFailedError,
        RangeNotSatisfiableError,
        ServiceUnavailableError,
        UnauthorizedError,
    )
    from . import admin
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .admin import GetSystemLogsRequestLevel, GetUserHistoryRequestHistoryType
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "AuctionId": ".types",
    "AuctionStatus": ".types",
    "BadRequestError": ".errors",
    "ConflictError": ".errors",
    "CurrencyName": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Email": ".types",
    "ExpectationFailedError": ".errors",
    "FeedbackId": ".types",
    "FeedbackPreview": ".types",
    "FeedbackWithUsername": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "Gacha": ".types",
    "GachaAttributes": ".types",
    "GachaId": ".types",
    "GachaRarity": ".types",
    "GachaStat": ".types",
    "GetSystemLogsRequestLevel": ".admin",
    "GetUserHistory200Response": ".types",
    "GetUserHistoryRequestHistoryType": ".admin",
    "HistoryListBundle": ".types",
    "HistoryListBundleInner": ".types",
    "HistoryListIngame": ".types",
    "HistoryListIngameInner": ".types",
    "ItemId": ".types",
    "Log": ".types",
    "LogLevel": ".types",
    "NotAcceptableError": ".errors",
    "NotFoundError": ".errors",
    "Pool": ".types",
    "PoolId": ".types",
    "PreconditionFailedError": ".errors",
    "RangeNotSatisfiableError": ".errors",
    "Roles": ".types",
    "ServiceUnavailableError": ".errors",
    "UnauthorizedError": ".errors",
    "UserFull": ".types",
    "UserId": ".types",
    "Username": ".types",
    "__version__": ".version",
    "admin": ".admin",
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
    "AsyncFernApi",
    "AuctionId",
    "AuctionStatus",
    "BadRequestError",
    "ConflictError",
    "CurrencyName",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Email",
    "ExpectationFailedError",
    "FeedbackId",
    "FeedbackPreview",
    "FeedbackWithUsername",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "Gacha",
    "GachaAttributes",
    "GachaId",
    "GachaRarity",
    "GachaStat",
    "GetSystemLogsRequestLevel",
    "GetUserHistory200Response",
    "GetUserHistoryRequestHistoryType",
    "HistoryListBundle",
    "HistoryListBundleInner",
    "HistoryListIngame",
    "HistoryListIngameInner",
    "ItemId",
    "Log",
    "LogLevel",
    "NotAcceptableError",
    "NotFoundError",
    "Pool",
    "PoolId",
    "PreconditionFailedError",
    "RangeNotSatisfiableError",
    "Roles",
    "ServiceUnavailableError",
    "UnauthorizedError",
    "UserFull",
    "UserId",
    "Username",
    "__version__",
    "admin",
]
