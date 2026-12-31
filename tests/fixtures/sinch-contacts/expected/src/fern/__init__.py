



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BadRequest,
        Contact,
        ContactBase,
        ContactDetails,
        ContactId,
        ContactNotFoundError,
        CreateContactRequest,
        GetMessagesResponse,
        GetMessagesResponseData,
        GetMessagesResponseDataContactsValue,
        ListContactsResponse,
        Message,
        MessageCommonProps,
        MessageContact,
        MessageDeliveryEvent,
        MessageDeliveryEventStatus,
        MessageNotFoundError,
        MessageStatus,
        MessageStatusStatus,
        ServerErrorBody,
        UnauthorizedErrorBody,
        UpdateContactRequest,
    )
    from .errors import BadRequestError, InternalServerError, NotFoundError, UnauthorizedError
    from . import contacts, messages
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequest": ".types",
    "BadRequestError": ".errors",
    "Contact": ".types",
    "ContactBase": ".types",
    "ContactDetails": ".types",
    "ContactId": ".types",
    "ContactNotFoundError": ".types",
    "CreateContactRequest": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetMessagesResponse": ".types",
    "GetMessagesResponseData": ".types",
    "GetMessagesResponseDataContactsValue": ".types",
    "InternalServerError": ".errors",
    "ListContactsResponse": ".types",
    "Message": ".types",
    "MessageCommonProps": ".types",
    "MessageContact": ".types",
    "MessageDeliveryEvent": ".types",
    "MessageDeliveryEventStatus": ".types",
    "MessageNotFoundError": ".types",
    "MessageStatus": ".types",
    "MessageStatusStatus": ".types",
    "NotFoundError": ".errors",
    "ServerErrorBody": ".types",
    "UnauthorizedError": ".errors",
    "UnauthorizedErrorBody": ".types",
    "UpdateContactRequest": ".types",
    "__version__": ".version",
    "contacts": ".contacts",
    "messages": ".messages",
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
    "BadRequest",
    "BadRequestError",
    "Contact",
    "ContactBase",
    "ContactDetails",
    "ContactId",
    "ContactNotFoundError",
    "CreateContactRequest",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "GetMessagesResponse",
    "GetMessagesResponseData",
    "GetMessagesResponseDataContactsValue",
    "InternalServerError",
    "ListContactsResponse",
    "Message",
    "MessageCommonProps",
    "MessageContact",
    "MessageDeliveryEvent",
    "MessageDeliveryEventStatus",
    "MessageNotFoundError",
    "MessageStatus",
    "MessageStatusStatus",
    "NotFoundError",
    "ServerErrorBody",
    "UnauthorizedError",
    "UnauthorizedErrorBody",
    "UpdateContactRequest",
    "__version__",
    "contacts",
    "messages",
]
