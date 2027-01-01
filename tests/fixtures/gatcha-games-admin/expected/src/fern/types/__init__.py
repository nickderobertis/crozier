



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .auction_id import AuctionId
    from .auction_status import AuctionStatus
    from .currency_name import CurrencyName
    from .email import Email
    from .feedback_id import FeedbackId
    from .feedback_preview import FeedbackPreview
    from .feedback_with_username import FeedbackWithUsername
    from .gacha import Gacha
    from .gacha_attributes import GachaAttributes
    from .gacha_id import GachaId
    from .gacha_rarity import GachaRarity
    from .gacha_stat import GachaStat
    from .get_user_history200response import GetUserHistory200Response
    from .history_list_bundle import HistoryListBundle
    from .history_list_bundle_inner import HistoryListBundleInner
    from .history_list_ingame import HistoryListIngame
    from .history_list_ingame_inner import HistoryListIngameInner
    from .item_id import ItemId
    from .log import Log
    from .log_level import LogLevel
    from .pool import Pool
    from .pool_id import PoolId
    from .roles import Roles
    from .user_full import UserFull
    from .user_id import UserId
    from .username import Username
_dynamic_imports: typing.Dict[str, str] = {
    "AuctionId": ".auction_id",
    "AuctionStatus": ".auction_status",
    "CurrencyName": ".currency_name",
    "Email": ".email",
    "FeedbackId": ".feedback_id",
    "FeedbackPreview": ".feedback_preview",
    "FeedbackWithUsername": ".feedback_with_username",
    "Gacha": ".gacha",
    "GachaAttributes": ".gacha_attributes",
    "GachaId": ".gacha_id",
    "GachaRarity": ".gacha_rarity",
    "GachaStat": ".gacha_stat",
    "GetUserHistory200Response": ".get_user_history200response",
    "HistoryListBundle": ".history_list_bundle",
    "HistoryListBundleInner": ".history_list_bundle_inner",
    "HistoryListIngame": ".history_list_ingame",
    "HistoryListIngameInner": ".history_list_ingame_inner",
    "ItemId": ".item_id",
    "Log": ".log",
    "LogLevel": ".log_level",
    "Pool": ".pool",
    "PoolId": ".pool_id",
    "Roles": ".roles",
    "UserFull": ".user_full",
    "UserId": ".user_id",
    "Username": ".username",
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
    "AuctionId",
    "AuctionStatus",
    "CurrencyName",
    "Email",
    "FeedbackId",
    "FeedbackPreview",
    "FeedbackWithUsername",
    "Gacha",
    "GachaAttributes",
    "GachaId",
    "GachaRarity",
    "GachaStat",
    "GetUserHistory200Response",
    "HistoryListBundle",
    "HistoryListBundleInner",
    "HistoryListIngame",
    "HistoryListIngameInner",
    "ItemId",
    "Log",
    "LogLevel",
    "Pool",
    "PoolId",
    "Roles",
    "UserFull",
    "UserId",
    "Username",
]
