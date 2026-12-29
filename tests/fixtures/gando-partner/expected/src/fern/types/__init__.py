



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .error_envelope import ErrorEnvelope
    from .error_envelope_error import ErrorEnvelopeError
    from .error_envelope_error_code import ErrorEnvelopeErrorCode
    from .particulier_client import ParticulierClient
    from .particulier_partner_client_patch import ParticulierPartnerClientPatch
    from .partner_client_patch_body import (
        PartnerClientPatchBody,
        PartnerClientPatchBody_Particulier,
        PartnerClientPatchBody_Professionnel,
    )
    from .partner_create_client_body import (
        PartnerCreateClientBody,
        PartnerCreateClientBody_Particulier,
        PartnerCreateClientBody_Professionnel,
    )
    from .professionnel_client import ProfessionnelClient
    from .professionnel_partner_client_patch import ProfessionnelPartnerClientPatch
    from .webhook_caution_status_changed_event import WebhookCautionStatusChangedEvent
    from .webhook_caution_status_changed_event_data import WebhookCautionStatusChangedEventData
    from .webhook_caution_status_changed_event_data_client import WebhookCautionStatusChangedEventDataClient
    from .webhook_caution_status_changed_event_data_partner_context import (
        WebhookCautionStatusChangedEventDataPartnerContext,
    )
    from .webhook_caution_status_changed_event_data_previous_status import (
        WebhookCautionStatusChangedEventDataPreviousStatus,
    )
    from .webhook_caution_status_changed_event_data_status import WebhookCautionStatusChangedEventDataStatus
    from .webhook_caution_status_changed_event_event import WebhookCautionStatusChangedEventEvent
    from .webhook_rental_operator_linked_event import WebhookRentalOperatorLinkedEvent
    from .webhook_rental_operator_linked_event_data import WebhookRentalOperatorLinkedEventData
    from .webhook_rental_operator_linked_event_event import WebhookRentalOperatorLinkedEventEvent
_dynamic_imports: typing.Dict[str, str] = {
    "ErrorEnvelope": ".error_envelope",
    "ErrorEnvelopeError": ".error_envelope_error",
    "ErrorEnvelopeErrorCode": ".error_envelope_error_code",
    "ParticulierClient": ".particulier_client",
    "ParticulierPartnerClientPatch": ".particulier_partner_client_patch",
    "PartnerClientPatchBody": ".partner_client_patch_body",
    "PartnerClientPatchBody_Particulier": ".partner_client_patch_body",
    "PartnerClientPatchBody_Professionnel": ".partner_client_patch_body",
    "PartnerCreateClientBody": ".partner_create_client_body",
    "PartnerCreateClientBody_Particulier": ".partner_create_client_body",
    "PartnerCreateClientBody_Professionnel": ".partner_create_client_body",
    "ProfessionnelClient": ".professionnel_client",
    "ProfessionnelPartnerClientPatch": ".professionnel_partner_client_patch",
    "WebhookCautionStatusChangedEvent": ".webhook_caution_status_changed_event",
    "WebhookCautionStatusChangedEventData": ".webhook_caution_status_changed_event_data",
    "WebhookCautionStatusChangedEventDataClient": ".webhook_caution_status_changed_event_data_client",
    "WebhookCautionStatusChangedEventDataPartnerContext": ".webhook_caution_status_changed_event_data_partner_context",
    "WebhookCautionStatusChangedEventDataPreviousStatus": ".webhook_caution_status_changed_event_data_previous_status",
    "WebhookCautionStatusChangedEventDataStatus": ".webhook_caution_status_changed_event_data_status",
    "WebhookCautionStatusChangedEventEvent": ".webhook_caution_status_changed_event_event",
    "WebhookRentalOperatorLinkedEvent": ".webhook_rental_operator_linked_event",
    "WebhookRentalOperatorLinkedEventData": ".webhook_rental_operator_linked_event_data",
    "WebhookRentalOperatorLinkedEventEvent": ".webhook_rental_operator_linked_event_event",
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
    "ErrorEnvelope",
    "ErrorEnvelopeError",
    "ErrorEnvelopeErrorCode",
    "ParticulierClient",
    "ParticulierPartnerClientPatch",
    "PartnerClientPatchBody",
    "PartnerClientPatchBody_Particulier",
    "PartnerClientPatchBody_Professionnel",
    "PartnerCreateClientBody",
    "PartnerCreateClientBody_Particulier",
    "PartnerCreateClientBody_Professionnel",
    "ProfessionnelClient",
    "ProfessionnelPartnerClientPatch",
    "WebhookCautionStatusChangedEvent",
    "WebhookCautionStatusChangedEventData",
    "WebhookCautionStatusChangedEventDataClient",
    "WebhookCautionStatusChangedEventDataPartnerContext",
    "WebhookCautionStatusChangedEventDataPreviousStatus",
    "WebhookCautionStatusChangedEventDataStatus",
    "WebhookCautionStatusChangedEventEvent",
    "WebhookRentalOperatorLinkedEvent",
    "WebhookRentalOperatorLinkedEventData",
    "WebhookRentalOperatorLinkedEventEvent",
]
