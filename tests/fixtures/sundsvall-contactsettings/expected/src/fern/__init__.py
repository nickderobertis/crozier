



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BadRequestErrorBody,
        ConstraintViolationProblem,
        ContactChannel,
        ContactMethod,
        ContactSetting,
        Delegate,
        Filter,
        FindDelegatesParameters,
        MultiValueMapStringString,
        Operator,
        Problem,
        Rule,
        ThrowableProblem,
        Violation,
    )
    from .errors import BadRequestError, ConflictError, InternalServerError, NotFoundError
    from . import api, contact_settings, delegates
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "BadRequestErrorBody": ".types",
    "ConflictError": ".errors",
    "ConstraintViolationProblem": ".types",
    "ContactChannel": ".types",
    "ContactMethod": ".types",
    "ContactSetting": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Delegate": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "Filter": ".types",
    "FindDelegatesParameters": ".types",
    "InternalServerError": ".errors",
    "MultiValueMapStringString": ".types",
    "NotFoundError": ".errors",
    "Operator": ".types",
    "Problem": ".types",
    "Rule": ".types",
    "ThrowableProblem": ".types",
    "Violation": ".types",
    "__version__": ".version",
    "api": ".api",
    "contact_settings": ".contact_settings",
    "delegates": ".delegates",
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
    "BadRequestErrorBody",
    "ConflictError",
    "ConstraintViolationProblem",
    "ContactChannel",
    "ContactMethod",
    "ContactSetting",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Delegate",
    "FernApi",
    "FernApiEnvironment",
    "Filter",
    "FindDelegatesParameters",
    "InternalServerError",
    "MultiValueMapStringString",
    "NotFoundError",
    "Operator",
    "Problem",
    "Rule",
    "ThrowableProblem",
    "Violation",
    "__version__",
    "api",
    "contact_settings",
    "delegates",
]
