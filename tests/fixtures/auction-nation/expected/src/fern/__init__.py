



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AccessControlVm,
        AuctionItemDetailsVm,
        AuctionItemDto,
        AuctionItemsVm,
        BidDto,
        BidDtoAuctionTitle,
        BidVm,
        Category,
        DeliveryMethod,
        ListingsQueryParams,
        ListingsVm,
        LookupDto,
        Permissions,
        ProblemDetails,
        PublicStatus,
        RoleDto,
        RolesVm,
        TodoItemDto,
        TodoListDto,
        TodosVm,
        UserDetailsVm,
        UserDto,
        UsersVm,
        WeatherForecast,
    )
    from .errors import BadRequestError, NotFoundError
    from . import accesscontrol, auctions, bid, listings, roles, todoitems, todolists, users, weatherforecast
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AccessControlVm": ".types",
    "AsyncFernApi": ".client",
    "AuctionItemDetailsVm": ".types",
    "AuctionItemDto": ".types",
    "AuctionItemsVm": ".types",
    "BadRequestError": ".errors",
    "BidDto": ".types",
    "BidDtoAuctionTitle": ".types",
    "BidVm": ".types",
    "Category": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeliveryMethod": ".types",
    "FernApi": ".client",
    "ListingsQueryParams": ".types",
    "ListingsVm": ".types",
    "LookupDto": ".types",
    "NotFoundError": ".errors",
    "Permissions": ".types",
    "ProblemDetails": ".types",
    "PublicStatus": ".types",
    "RoleDto": ".types",
    "RolesVm": ".types",
    "TodoItemDto": ".types",
    "TodoListDto": ".types",
    "TodosVm": ".types",
    "UserDetailsVm": ".types",
    "UserDto": ".types",
    "UsersVm": ".types",
    "WeatherForecast": ".types",
    "__version__": ".version",
    "accesscontrol": ".accesscontrol",
    "auctions": ".auctions",
    "bid": ".bid",
    "listings": ".listings",
    "roles": ".roles",
    "todoitems": ".todoitems",
    "todolists": ".todolists",
    "users": ".users",
    "weatherforecast": ".weatherforecast",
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
    "AccessControlVm",
    "AsyncFernApi",
    "AuctionItemDetailsVm",
    "AuctionItemDto",
    "AuctionItemsVm",
    "BadRequestError",
    "BidDto",
    "BidDtoAuctionTitle",
    "BidVm",
    "Category",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeliveryMethod",
    "FernApi",
    "ListingsQueryParams",
    "ListingsVm",
    "LookupDto",
    "NotFoundError",
    "Permissions",
    "ProblemDetails",
    "PublicStatus",
    "RoleDto",
    "RolesVm",
    "TodoItemDto",
    "TodoListDto",
    "TodosVm",
    "UserDetailsVm",
    "UserDto",
    "UsersVm",
    "WeatherForecast",
    "__version__",
    "accesscontrol",
    "auctions",
    "bid",
    "listings",
    "roles",
    "todoitems",
    "todolists",
    "users",
    "weatherforecast",
]
