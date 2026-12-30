



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .donate_service_add_coins_request_amount import DonateServiceAddCoinsRequestAmount
    from .donate_service_deduct_coins_request_amount import DonateServiceDeductCoinsRequestAmount
    from .donate_service_update_shop_item_request_price import DonateServiceUpdateShopItemRequestPrice
    from .donate_v1create_shop_item_request_price import DonateV1CreateShopItemRequestPrice
_dynamic_imports: typing.Dict[str, str] = {
    "DonateServiceAddCoinsRequestAmount": ".donate_service_add_coins_request_amount",
    "DonateServiceDeductCoinsRequestAmount": ".donate_service_deduct_coins_request_amount",
    "DonateServiceUpdateShopItemRequestPrice": ".donate_service_update_shop_item_request_price",
    "DonateV1CreateShopItemRequestPrice": ".donate_v1create_shop_item_request_price",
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
    "DonateServiceAddCoinsRequestAmount",
    "DonateServiceDeductCoinsRequestAmount",
    "DonateServiceUpdateShopItemRequestPrice",
    "DonateV1CreateShopItemRequestPrice",
]
