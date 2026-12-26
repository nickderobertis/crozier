



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .asset_id import AssetId
    from .category import Category
    from .entry_id import EntryId
    from .flat_price import FlatPrice
    from .flat_price_type import FlatPriceType
    from .get_balances_request_category import GetBalancesRequestCategory
    from .hash import Hash
    from .proof import Proof
    from .rate_card import RateCard, RateCard_FlatFee, RateCard_Usage
    from .rate_card_flat_fee import RateCardFlatFee
    from .rate_card_usage import RateCardUsage
    from .transaction_base import TransactionBase
_dynamic_imports: typing.Dict[str, str] = {
    "AssetId": ".asset_id",
    "Category": ".category",
    "EntryId": ".entry_id",
    "FlatPrice": ".flat_price",
    "FlatPriceType": ".flat_price_type",
    "GetBalancesRequestCategory": ".get_balances_request_category",
    "Hash": ".hash",
    "Proof": ".proof",
    "RateCard": ".rate_card",
    "RateCardFlatFee": ".rate_card_flat_fee",
    "RateCardUsage": ".rate_card_usage",
    "RateCard_FlatFee": ".rate_card",
    "RateCard_Usage": ".rate_card",
    "TransactionBase": ".transaction_base",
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
    "Category",
    "EntryId",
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
]
