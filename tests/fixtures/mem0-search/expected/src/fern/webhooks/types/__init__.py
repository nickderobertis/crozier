



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_webhook_request_event_types_item import CreateWebhookRequestEventTypesItem
    from .create_webhook_response import CreateWebhookResponse
    from .delete_webhook_response import DeleteWebhookResponse
    from .get_project_webhooks_response_item import GetProjectWebhooksResponseItem
    from .update_webhook_request_event_types_item import UpdateWebhookRequestEventTypesItem
    from .update_webhook_response import UpdateWebhookResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateWebhookRequestEventTypesItem": ".create_webhook_request_event_types_item",
    "CreateWebhookResponse": ".create_webhook_response",
    "DeleteWebhookResponse": ".delete_webhook_response",
    "GetProjectWebhooksResponseItem": ".get_project_webhooks_response_item",
    "UpdateWebhookRequestEventTypesItem": ".update_webhook_request_event_types_item",
    "UpdateWebhookResponse": ".update_webhook_response",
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
    "CreateWebhookRequestEventTypesItem",
    "CreateWebhookResponse",
    "DeleteWebhookResponse",
    "GetProjectWebhooksResponseItem",
    "UpdateWebhookRequestEventTypesItem",
    "UpdateWebhookResponse",
]
