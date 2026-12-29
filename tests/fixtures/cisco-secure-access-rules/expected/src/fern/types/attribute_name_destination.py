

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeNameDestination(enum.StrEnum):
    """
    The name of the attribute for the source components.
    """

    UMBRELLA_DESTINATION_ALL = "umbrella.destination.all"
    UMBRELLA_DESTINATION_NETWORK_OBJECT_IDS = "umbrella.destination.networkObjectIds"
    UMBRELLA_DESTINATION_NETWORK_OBJECT_GROUP_IDS = "umbrella.destination.networkObjectGroupIds"
    UMBRELLA_DESTINATION_SERVICE_OBJECT_IDS = "umbrella.destination.serviceObjectIds"
    UMBRELLA_DESTINATION_SERVICE_OBJECT_GROUP_IDS = "umbrella.destination.serviceObjectGroupIds"
    UMBRELLA_DESTINATION_APPLICATION_IDS = "umbrella.destination.application_ids"
    UMBRELLA_DESTINATION_APPLICATION_LIST_IDS = "umbrella.destination.application_list_ids"
    UMBRELLA_DESTINATION_PRIVATE_APPLICATION_IDS = "umbrella.destination.private_application_ids"
    UMBRELLA_DESTINATION_PRIVATE_APPLICATION_GROUP_IDS = "umbrella.destination.private_application_group_ids"
    UMBRELLA_DESTINATION_CATEGORY_IDS = "umbrella.destination.category_ids"
    UMBRELLA_DESTINATION_CATEGORY_LIST_IDS = "umbrella.destination.category_list_ids"
    UMBRELLA_DESTINATION_DESTINATION_LIST_IDS = "umbrella.destination.destination_list_ids"
    UMBRELLA_DESTINATION_GEOLOCATIONS = "umbrella.destination.geolocations"
    UMBRELLA_DESTINATION_PRIVATE_RESOURCE_IDS = "umbrella.destination.private_resource_ids"

    def visit(
        self,
        umbrella_destination_all: typing.Callable[[], T_Result],
        umbrella_destination_network_object_ids: typing.Callable[[], T_Result],
        umbrella_destination_network_object_group_ids: typing.Callable[[], T_Result],
        umbrella_destination_service_object_ids: typing.Callable[[], T_Result],
        umbrella_destination_service_object_group_ids: typing.Callable[[], T_Result],
        umbrella_destination_application_ids: typing.Callable[[], T_Result],
        umbrella_destination_application_list_ids: typing.Callable[[], T_Result],
        umbrella_destination_private_application_ids: typing.Callable[[], T_Result],
        umbrella_destination_private_application_group_ids: typing.Callable[[], T_Result],
        umbrella_destination_category_ids: typing.Callable[[], T_Result],
        umbrella_destination_category_list_ids: typing.Callable[[], T_Result],
        umbrella_destination_destination_list_ids: typing.Callable[[], T_Result],
        umbrella_destination_geolocations: typing.Callable[[], T_Result],
        umbrella_destination_private_resource_ids: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_ALL:
            return umbrella_destination_all()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_NETWORK_OBJECT_IDS:
            return umbrella_destination_network_object_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_NETWORK_OBJECT_GROUP_IDS:
            return umbrella_destination_network_object_group_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_SERVICE_OBJECT_IDS:
            return umbrella_destination_service_object_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_SERVICE_OBJECT_GROUP_IDS:
            return umbrella_destination_service_object_group_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_APPLICATION_IDS:
            return umbrella_destination_application_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_APPLICATION_LIST_IDS:
            return umbrella_destination_application_list_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_PRIVATE_APPLICATION_IDS:
            return umbrella_destination_private_application_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_PRIVATE_APPLICATION_GROUP_IDS:
            return umbrella_destination_private_application_group_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_CATEGORY_IDS:
            return umbrella_destination_category_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_CATEGORY_LIST_IDS:
            return umbrella_destination_category_list_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_DESTINATION_LIST_IDS:
            return umbrella_destination_destination_list_ids()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_GEOLOCATIONS:
            return umbrella_destination_geolocations()
        if self is AttributeNameDestination.UMBRELLA_DESTINATION_PRIVATE_RESOURCE_IDS:
            return umbrella_destination_private_resource_ids()
