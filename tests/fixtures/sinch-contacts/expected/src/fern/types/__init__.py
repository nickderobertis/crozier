



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request import BadRequest
    from .contact import Contact
    from .contact_base import ContactBase
    from .contact_details import ContactDetails
    from .contact_id import ContactId
    from .contact_not_found_error import ContactNotFoundError
    from .create_contact_request import CreateContactRequest
    from .get_messages_response import GetMessagesResponse
    from .get_messages_response_data import GetMessagesResponseData
    from .get_messages_response_data_contacts_value import GetMessagesResponseDataContactsValue
    from .list_contacts_response import ListContactsResponse
    from .message import Message
    from .message_common_props import MessageCommonProps
    from .message_contact import MessageContact
    from .message_delivery_event import MessageDeliveryEvent
    from .message_delivery_event_status import MessageDeliveryEventStatus
    from .message_not_found_error import MessageNotFoundError
    from .message_status import MessageStatus
    from .message_status_status import MessageStatusStatus
    from .server_error_body import ServerErrorBody
    from .unauthorized_error_body import UnauthorizedErrorBody
    from .update_contact_request import UpdateContactRequest
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequest": ".bad_request",
    "Contact": ".contact",
    "ContactBase": ".contact_base",
    "ContactDetails": ".contact_details",
    "ContactId": ".contact_id",
    "ContactNotFoundError": ".contact_not_found_error",
    "CreateContactRequest": ".create_contact_request",
    "GetMessagesResponse": ".get_messages_response",
    "GetMessagesResponseData": ".get_messages_response_data",
    "GetMessagesResponseDataContactsValue": ".get_messages_response_data_contacts_value",
    "ListContactsResponse": ".list_contacts_response",
    "Message": ".message",
    "MessageCommonProps": ".message_common_props",
    "MessageContact": ".message_contact",
    "MessageDeliveryEvent": ".message_delivery_event",
    "MessageDeliveryEventStatus": ".message_delivery_event_status",
    "MessageNotFoundError": ".message_not_found_error",
    "MessageStatus": ".message_status",
    "MessageStatusStatus": ".message_status_status",
    "ServerErrorBody": ".server_error_body",
    "UnauthorizedErrorBody": ".unauthorized_error_body",
    "UpdateContactRequest": ".update_contact_request",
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
    "BadRequest",
    "Contact",
    "ContactBase",
    "ContactDetails",
    "ContactId",
    "ContactNotFoundError",
    "CreateContactRequest",
    "GetMessagesResponse",
    "GetMessagesResponseData",
    "GetMessagesResponseDataContactsValue",
    "ListContactsResponse",
    "Message",
    "MessageCommonProps",
    "MessageContact",
    "MessageDeliveryEvent",
    "MessageDeliveryEventStatus",
    "MessageNotFoundError",
    "MessageStatus",
    "MessageStatusStatus",
    "ServerErrorBody",
    "UnauthorizedErrorBody",
    "UpdateContactRequest",
]
