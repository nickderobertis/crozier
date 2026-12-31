



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_user_response import CreateUserResponse
    from .get_current_user_response import GetCurrentUserResponse
    from .get_order_owner_response import GetOrderOwnerResponse
    from .get_payment_owner_response import GetPaymentOwnerResponse
    from .get_user_response import GetUserResponse
    from .list_user_media_response import ListUserMediaResponse
    from .list_user_orders_response import ListUserOrdersResponse
    from .list_user_payments_response import ListUserPaymentsResponse
    from .list_user_reviews_response import ListUserReviewsResponse
    from .list_users_response import ListUsersResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateUserResponse": ".create_user_response",
    "GetCurrentUserResponse": ".get_current_user_response",
    "GetOrderOwnerResponse": ".get_order_owner_response",
    "GetPaymentOwnerResponse": ".get_payment_owner_response",
    "GetUserResponse": ".get_user_response",
    "ListUserMediaResponse": ".list_user_media_response",
    "ListUserOrdersResponse": ".list_user_orders_response",
    "ListUserPaymentsResponse": ".list_user_payments_response",
    "ListUserReviewsResponse": ".list_user_reviews_response",
    "ListUsersResponse": ".list_users_response",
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
    "CreateUserResponse",
    "GetCurrentUserResponse",
    "GetOrderOwnerResponse",
    "GetPaymentOwnerResponse",
    "GetUserResponse",
    "ListUserMediaResponse",
    "ListUserOrdersResponse",
    "ListUserPaymentsResponse",
    "ListUserReviewsResponse",
    "ListUsersResponse",
]
