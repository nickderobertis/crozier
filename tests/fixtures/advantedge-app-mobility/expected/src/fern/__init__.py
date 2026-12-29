



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AdjacentAppInfoNotification,
        AdjacentAppInfoNotificationAdjacentAppInfo,
        AdjacentAppInfoSubscription,
        AdjacentAppInfoSubscriptionFilterCriteria,
        AdjacentAppInfoSubscriptionLinks,
        AdjacentAppInstanceInfo,
        AppMobilityServiceLevel,
        AppTerminationNotificationLinks,
        AssociateId,
        AssociateIdType,
        CommunicationInterface,
        CommunicationInterfaceIpAddresses,
        ContextTransferState,
        ExpiryNotification,
        InlineNotification,
        InlineSubscription,
        KeyValuePairs,
        Link,
        LinkType,
        MecHostInformation,
        MobilityProcedureNotification,
        MobilityProcedureNotificationTargetAppInfo,
        MobilityProcedureSubscription,
        MobilityProcedureSubscriptionFilterCriteria,
        MobilityProcedureSubscriptionLinks,
        MobilityStatus,
        OperationActionType,
        ProblemDetails,
        RegistrationInfo,
        RegistrationInfoDeviceInformation,
        RegistrationInfoServiceConsumerId,
        SubscriptionLinkList,
        SubscriptionLinkListLinks,
        SubscriptionLinkListSubscription,
        SubscriptionType,
        TestNotification,
        TestNotificationLinks,
        TimeStamp,
        WebsockNotifConfig,
    )
    from .errors import (
        BadRequestError,
        ForbiddenError,
        NotAcceptableError,
        NotFoundError,
        PreconditionFailedError,
        TooManyRequestsError,
        UnauthorizedError,
        UnprocessableEntityError,
        UnsupportedMediaTypeError,
    )
    from . import amsi, unsupported
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AdjacentAppInfoNotification": ".types",
    "AdjacentAppInfoNotificationAdjacentAppInfo": ".types",
    "AdjacentAppInfoSubscription": ".types",
    "AdjacentAppInfoSubscriptionFilterCriteria": ".types",
    "AdjacentAppInfoSubscriptionLinks": ".types",
    "AdjacentAppInstanceInfo": ".types",
    "AppMobilityServiceLevel": ".types",
    "AppTerminationNotificationLinks": ".types",
    "AssociateId": ".types",
    "AssociateIdType": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "CommunicationInterface": ".types",
    "CommunicationInterfaceIpAddresses": ".types",
    "ContextTransferState": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "ExpiryNotification": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "InlineNotification": ".types",
    "InlineSubscription": ".types",
    "KeyValuePairs": ".types",
    "Link": ".types",
    "LinkType": ".types",
    "MecHostInformation": ".types",
    "MobilityProcedureNotification": ".types",
    "MobilityProcedureNotificationTargetAppInfo": ".types",
    "MobilityProcedureSubscription": ".types",
    "MobilityProcedureSubscriptionFilterCriteria": ".types",
    "MobilityProcedureSubscriptionLinks": ".types",
    "MobilityStatus": ".types",
    "NotAcceptableError": ".errors",
    "NotFoundError": ".errors",
    "OperationActionType": ".types",
    "PreconditionFailedError": ".errors",
    "ProblemDetails": ".types",
    "RegistrationInfo": ".types",
    "RegistrationInfoDeviceInformation": ".types",
    "RegistrationInfoServiceConsumerId": ".types",
    "SubscriptionLinkList": ".types",
    "SubscriptionLinkListLinks": ".types",
    "SubscriptionLinkListSubscription": ".types",
    "SubscriptionType": ".types",
    "TestNotification": ".types",
    "TestNotificationLinks": ".types",
    "TimeStamp": ".types",
    "TooManyRequestsError": ".errors",
    "UnauthorizedError": ".errors",
    "UnprocessableEntityError": ".errors",
    "UnsupportedMediaTypeError": ".errors",
    "WebsockNotifConfig": ".types",
    "__version__": ".version",
    "amsi": ".amsi",
    "unsupported": ".unsupported",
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
    "AdjacentAppInfoNotification",
    "AdjacentAppInfoNotificationAdjacentAppInfo",
    "AdjacentAppInfoSubscription",
    "AdjacentAppInfoSubscriptionFilterCriteria",
    "AdjacentAppInfoSubscriptionLinks",
    "AdjacentAppInstanceInfo",
    "AppMobilityServiceLevel",
    "AppTerminationNotificationLinks",
    "AssociateId",
    "AssociateIdType",
    "AsyncFernApi",
    "BadRequestError",
    "CommunicationInterface",
    "CommunicationInterfaceIpAddresses",
    "ContextTransferState",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "ExpiryNotification",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "InlineNotification",
    "InlineSubscription",
    "KeyValuePairs",
    "Link",
    "LinkType",
    "MecHostInformation",
    "MobilityProcedureNotification",
    "MobilityProcedureNotificationTargetAppInfo",
    "MobilityProcedureSubscription",
    "MobilityProcedureSubscriptionFilterCriteria",
    "MobilityProcedureSubscriptionLinks",
    "MobilityStatus",
    "NotAcceptableError",
    "NotFoundError",
    "OperationActionType",
    "PreconditionFailedError",
    "ProblemDetails",
    "RegistrationInfo",
    "RegistrationInfoDeviceInformation",
    "RegistrationInfoServiceConsumerId",
    "SubscriptionLinkList",
    "SubscriptionLinkListLinks",
    "SubscriptionLinkListSubscription",
    "SubscriptionType",
    "TestNotification",
    "TestNotificationLinks",
    "TimeStamp",
    "TooManyRequestsError",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "UnsupportedMediaTypeError",
    "WebsockNotifConfig",
    "__version__",
    "amsi",
    "unsupported",
]
