



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .adjacent_app_info_notification import AdjacentAppInfoNotification
    from .adjacent_app_info_notification_adjacent_app_info import AdjacentAppInfoNotificationAdjacentAppInfo
    from .adjacent_app_info_subscription import AdjacentAppInfoSubscription
    from .adjacent_app_info_subscription_filter_criteria import AdjacentAppInfoSubscriptionFilterCriteria
    from .adjacent_app_info_subscription_links import AdjacentAppInfoSubscriptionLinks
    from .adjacent_app_instance_info import AdjacentAppInstanceInfo
    from .app_mobility_service_level import AppMobilityServiceLevel
    from .app_termination_notification_links import AppTerminationNotificationLinks
    from .associate_id import AssociateId
    from .associate_id_type import AssociateIdType
    from .communication_interface import CommunicationInterface
    from .communication_interface_ip_addresses import CommunicationInterfaceIpAddresses
    from .context_transfer_state import ContextTransferState
    from .expiry_notification import ExpiryNotification
    from .inline_notification import InlineNotification
    from .inline_subscription import InlineSubscription
    from .key_value_pairs import KeyValuePairs
    from .link import Link
    from .link_type import LinkType
    from .mec_host_information import MecHostInformation
    from .mobility_procedure_notification import MobilityProcedureNotification
    from .mobility_procedure_notification_target_app_info import MobilityProcedureNotificationTargetAppInfo
    from .mobility_procedure_subscription import MobilityProcedureSubscription
    from .mobility_procedure_subscription_filter_criteria import MobilityProcedureSubscriptionFilterCriteria
    from .mobility_procedure_subscription_links import MobilityProcedureSubscriptionLinks
    from .mobility_status import MobilityStatus
    from .operation_action_type import OperationActionType
    from .problem_details import ProblemDetails
    from .registration_info import RegistrationInfo
    from .registration_info_device_information import RegistrationInfoDeviceInformation
    from .registration_info_service_consumer_id import RegistrationInfoServiceConsumerId
    from .subscription_link_list import SubscriptionLinkList
    from .subscription_link_list_links import SubscriptionLinkListLinks
    from .subscription_link_list_subscription import SubscriptionLinkListSubscription
    from .subscription_type import SubscriptionType
    from .test_notification import TestNotification
    from .test_notification_links import TestNotificationLinks
    from .time_stamp import TimeStamp
    from .websock_notif_config import WebsockNotifConfig
_dynamic_imports: typing.Dict[str, str] = {
    "AdjacentAppInfoNotification": ".adjacent_app_info_notification",
    "AdjacentAppInfoNotificationAdjacentAppInfo": ".adjacent_app_info_notification_adjacent_app_info",
    "AdjacentAppInfoSubscription": ".adjacent_app_info_subscription",
    "AdjacentAppInfoSubscriptionFilterCriteria": ".adjacent_app_info_subscription_filter_criteria",
    "AdjacentAppInfoSubscriptionLinks": ".adjacent_app_info_subscription_links",
    "AdjacentAppInstanceInfo": ".adjacent_app_instance_info",
    "AppMobilityServiceLevel": ".app_mobility_service_level",
    "AppTerminationNotificationLinks": ".app_termination_notification_links",
    "AssociateId": ".associate_id",
    "AssociateIdType": ".associate_id_type",
    "CommunicationInterface": ".communication_interface",
    "CommunicationInterfaceIpAddresses": ".communication_interface_ip_addresses",
    "ContextTransferState": ".context_transfer_state",
    "ExpiryNotification": ".expiry_notification",
    "InlineNotification": ".inline_notification",
    "InlineSubscription": ".inline_subscription",
    "KeyValuePairs": ".key_value_pairs",
    "Link": ".link",
    "LinkType": ".link_type",
    "MecHostInformation": ".mec_host_information",
    "MobilityProcedureNotification": ".mobility_procedure_notification",
    "MobilityProcedureNotificationTargetAppInfo": ".mobility_procedure_notification_target_app_info",
    "MobilityProcedureSubscription": ".mobility_procedure_subscription",
    "MobilityProcedureSubscriptionFilterCriteria": ".mobility_procedure_subscription_filter_criteria",
    "MobilityProcedureSubscriptionLinks": ".mobility_procedure_subscription_links",
    "MobilityStatus": ".mobility_status",
    "OperationActionType": ".operation_action_type",
    "ProblemDetails": ".problem_details",
    "RegistrationInfo": ".registration_info",
    "RegistrationInfoDeviceInformation": ".registration_info_device_information",
    "RegistrationInfoServiceConsumerId": ".registration_info_service_consumer_id",
    "SubscriptionLinkList": ".subscription_link_list",
    "SubscriptionLinkListLinks": ".subscription_link_list_links",
    "SubscriptionLinkListSubscription": ".subscription_link_list_subscription",
    "SubscriptionType": ".subscription_type",
    "TestNotification": ".test_notification",
    "TestNotificationLinks": ".test_notification_links",
    "TimeStamp": ".time_stamp",
    "WebsockNotifConfig": ".websock_notif_config",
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
    "CommunicationInterface",
    "CommunicationInterfaceIpAddresses",
    "ContextTransferState",
    "ExpiryNotification",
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
    "OperationActionType",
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
    "WebsockNotifConfig",
]
