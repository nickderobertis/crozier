



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .access_control_vm import AccessControlVm
    from .auction_item_details_vm import AuctionItemDetailsVm
    from .auction_item_dto import AuctionItemDto
    from .auction_items_vm import AuctionItemsVm
    from .bid_dto import BidDto
    from .bid_dto_auction_title import BidDtoAuctionTitle
    from .bid_vm import BidVm
    from .category import Category
    from .delivery_method import DeliveryMethod
    from .listings_query_params import ListingsQueryParams
    from .listings_vm import ListingsVm
    from .lookup_dto import LookupDto
    from .permissions import Permissions
    from .problem_details import ProblemDetails
    from .public_status import PublicStatus
    from .role_dto import RoleDto
    from .roles_vm import RolesVm
    from .todo_item_dto import TodoItemDto
    from .todo_list_dto import TodoListDto
    from .todos_vm import TodosVm
    from .user_details_vm import UserDetailsVm
    from .user_dto import UserDto
    from .users_vm import UsersVm
    from .weather_forecast import WeatherForecast
_dynamic_imports: typing.Dict[str, str] = {
    "AccessControlVm": ".access_control_vm",
    "AuctionItemDetailsVm": ".auction_item_details_vm",
    "AuctionItemDto": ".auction_item_dto",
    "AuctionItemsVm": ".auction_items_vm",
    "BidDto": ".bid_dto",
    "BidDtoAuctionTitle": ".bid_dto_auction_title",
    "BidVm": ".bid_vm",
    "Category": ".category",
    "DeliveryMethod": ".delivery_method",
    "ListingsQueryParams": ".listings_query_params",
    "ListingsVm": ".listings_vm",
    "LookupDto": ".lookup_dto",
    "Permissions": ".permissions",
    "ProblemDetails": ".problem_details",
    "PublicStatus": ".public_status",
    "RoleDto": ".role_dto",
    "RolesVm": ".roles_vm",
    "TodoItemDto": ".todo_item_dto",
    "TodoListDto": ".todo_list_dto",
    "TodosVm": ".todos_vm",
    "UserDetailsVm": ".user_details_vm",
    "UserDto": ".user_dto",
    "UsersVm": ".users_vm",
    "WeatherForecast": ".weather_forecast",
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
    "AuctionItemDetailsVm",
    "AuctionItemDto",
    "AuctionItemsVm",
    "BidDto",
    "BidDtoAuctionTitle",
    "BidVm",
    "Category",
    "DeliveryMethod",
    "ListingsQueryParams",
    "ListingsVm",
    "LookupDto",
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
]
