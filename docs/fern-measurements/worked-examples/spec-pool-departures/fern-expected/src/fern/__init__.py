



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AssetId,
        Category,
        EntryId,
        FlatPrice,
        FlatPriceType,
        GetBalancesRequestCategory,
        Hash,
        Proof,
        RateCard,
        RateCardFlatFee,
        RateCardUsage,
        RateCard_FlatFee,
        RateCard_Usage,
        TransactionBase,
    )
    from . import apps, balances, catalog, debug
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AssetId": ".types",
    "AsyncFernApi": ".client",
    "Category": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EntryId": ".types",
    "FernApi": ".client",
    "FlatPrice": ".types",
    "FlatPriceType": ".types",
    "GetBalancesRequestCategory": ".types",
    "Hash": ".types",
    "Proof": ".types",
    "RateCard": ".types",
    "RateCardFlatFee": ".types",
    "RateCardUsage": ".types",
    "RateCard_FlatFee": ".types",
    "RateCard_Usage": ".types",
    "TransactionBase": ".types",
    "__version__": ".version",
    "apps": ".apps",
    "balances": ".balances",
    "catalog": ".catalog",
    "debug": ".debug",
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
    "AssetId",
    "AsyncFernApi",
    "Category",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EntryId",
    "FernApi",
    "FlatPrice",
    "FlatPriceType",
    "GetBalancesRequestCategory",
    "Hash",
    "Proof",
    "RateCard",
    "RateCardFlatFee",
    "RateCardUsage",
    "RateCard_FlatFee",
    "RateCard_Usage",
    "TransactionBase",
    "__version__",
    "apps",
    "balances",
    "catalog",
    "debug",
]
