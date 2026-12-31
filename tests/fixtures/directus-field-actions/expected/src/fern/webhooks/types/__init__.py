



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_webhook_response import CreateWebhookResponse
    from .get_webhook_response import GetWebhookResponse
    from .get_webhooks_response import GetWebhooksResponse
    from .update_webhook_response import UpdateWebhookResponse
    from .update_webhooks_request_data import UpdateWebhooksRequestData
    from .update_webhooks_response import UpdateWebhooksResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateWebhookResponse": ".create_webhook_response",
    "GetWebhookResponse": ".get_webhook_response",
    "GetWebhooksResponse": ".get_webhooks_response",
    "UpdateWebhookResponse": ".update_webhook_response",
    "UpdateWebhooksRequestData": ".update_webhooks_request_data",
    "UpdateWebhooksResponse": ".update_webhooks_response",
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
    "CreateWebhookResponse",
    "GetWebhookResponse",
    "GetWebhooksResponse",
    "UpdateWebhookResponse",
    "UpdateWebhooksRequestData",
    "UpdateWebhooksResponse",
]
