



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action import Action, Action_Email, Action_Webhook
    from .action_immutable import ActionImmutable
    from .action_kind import ActionKind
    from .action_mutable import ActionMutable
    from .action_result import ActionResult
    from .action_result_email_detail import ActionResultEmailDetail
    from .action_result_email_detail_state import ActionResultEmailDetailState
    from .email_action import EmailAction
    from .email_action_mutable import EmailActionMutable
    from .public_webhook_key import PublicWebhookKey
    from .raw_json_payload import RawJsonPayload
    from .service_error import ServiceError
    from .status_state import StatusState
    from .trigger_event_kind import TriggerEventKind
    from .webhook_action import WebhookAction
    from .webhook_action_mutable import WebhookActionMutable
_dynamic_imports: typing.Dict[str, str] = {
    "Action": ".action",
    "ActionImmutable": ".action_immutable",
    "ActionKind": ".action_kind",
    "ActionMutable": ".action_mutable",
    "ActionResult": ".action_result",
    "ActionResultEmailDetail": ".action_result_email_detail",
    "ActionResultEmailDetailState": ".action_result_email_detail_state",
    "Action_Email": ".action",
    "Action_Webhook": ".action",
    "EmailAction": ".email_action",
    "EmailActionMutable": ".email_action_mutable",
    "PublicWebhookKey": ".public_webhook_key",
    "RawJsonPayload": ".raw_json_payload",
    "ServiceError": ".service_error",
    "StatusState": ".status_state",
    "TriggerEventKind": ".trigger_event_kind",
    "WebhookAction": ".webhook_action",
    "WebhookActionMutable": ".webhook_action_mutable",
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
    "EmailAction",
    "EmailActionMutable",
    "PublicWebhookKey",
    "RawJsonPayload",
    "ServiceError",
    "StatusState",
    "TriggerEventKind",
    "WebhookAction",
    "WebhookActionMutable",
]
