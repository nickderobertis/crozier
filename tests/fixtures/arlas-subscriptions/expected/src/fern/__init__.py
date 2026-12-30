



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Error,
        Hits,
        Link,
        Subscription,
        SubscriptionListResource,
        UserSubscription,
        UserSubscriptionWithLinks,
    )
    from .errors import BadRequestError, ForbiddenError, NotFoundError, ServiceUnavailableError, UnauthorizedError
    from . import admin, end_user
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Error": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "Hits": ".types",
    "Link": ".types",
    "NotFoundError": ".errors",
    "ServiceUnavailableError": ".errors",
    "Subscription": ".types",
    "SubscriptionListResource": ".types",
    "UnauthorizedError": ".errors",
    "UserSubscription": ".types",
    "UserSubscriptionWithLinks": ".types",
    "__version__": ".version",
    "admin": ".admin",
    "end_user": ".end_user",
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
    "BadRequestError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Error",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "Hits",
    "Link",
    "NotFoundError",
    "ServiceUnavailableError",
    "Subscription",
    "SubscriptionListResource",
    "UnauthorizedError",
    "UserSubscription",
    "UserSubscriptionWithLinks",
    "__version__",
    "admin",
    "end_user",
]
