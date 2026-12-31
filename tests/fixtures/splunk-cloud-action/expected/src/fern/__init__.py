



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Action,
        ActionImmutable,
        ActionKind,
        ActionMutable,
        ActionResult,
        ActionResultEmailDetail,
        ActionResultEmailDetailState,
        Action_Email,
        Action_Webhook,
        EmailAction,
        EmailActionMutable,
        PublicWebhookKey,
        RawJsonPayload,
        ServiceError,
        StatusState,
        TriggerEventKind,
        WebhookAction,
        WebhookActionMutable,
    )
    from .errors import (
        BadRequestError,
        ConflictError,
        ForbiddenError,
        NotFoundError,
        UnauthorizedError,
        UnprocessableEntityError,
    )
    from . import actions, webhook_keys
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .actions import TriggerEventActionMetadata
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "Action": ".types",
    "ActionImmutable": ".types",
    "ActionKind": ".types",
    "ActionMutable": ".types",
    "ActionResult": ".types",
    "ActionResultEmailDetail": ".types",
    "ActionResultEmailDetailState": ".types",
    "Action_Email": ".types",
    "Action_Webhook": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ConflictError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EmailAction": ".types",
    "EmailActionMutable": ".types",
    "FernApi": ".client",
    "ForbiddenError": ".errors",
    "NotFoundError": ".errors",
    "PublicWebhookKey": ".types",
    "RawJsonPayload": ".types",
    "ServiceError": ".types",
    "StatusState": ".types",
    "TriggerEventActionMetadata": ".actions",
    "TriggerEventKind": ".types",
    "UnauthorizedError": ".errors",
    "UnprocessableEntityError": ".errors",
    "WebhookAction": ".types",
    "WebhookActionMutable": ".types",
    "__version__": ".version",
    "actions": ".actions",
    "webhook_keys": ".webhook_keys",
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
    "Action",
    "ActionImmutable",
    "ActionKind",
    "ActionMutable",
    "ActionResult",
    "ActionResultEmailDetail",
    "ActionResultEmailDetailState",
    "Action_Email",
    "Action_Webhook",
    "AsyncFernApi",
    "BadRequestError",
    "ConflictError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EmailAction",
    "EmailActionMutable",
    "FernApi",
    "ForbiddenError",
    "NotFoundError",
    "PublicWebhookKey",
    "RawJsonPayload",
    "ServiceError",
    "StatusState",
    "TriggerEventActionMetadata",
    "TriggerEventKind",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "WebhookAction",
    "WebhookActionMutable",
    "__version__",
    "actions",
    "webhook_keys",
]
