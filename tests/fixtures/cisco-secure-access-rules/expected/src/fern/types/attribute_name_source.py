

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeNameSource(enum.StrEnum):
    """
    The name of the attributes for the source components.
    """

    UMBRELLA_SOURCE_ALL = "umbrella.source.all"
    UMBRELLA_SOURCE_NETWORK_OBJECT_IDS = "umbrella.source.networkObjectIds"
    UMBRELLA_SOURCE_NETWORK_OBJECT_GROUP_IDS = "umbrella.source.networkObjectGroupIds"
    UMBRELLA_SOURCE_IDENTITY_TYPE_IDS = "umbrella.source.identity_type_ids"
    UMBRELLA_SOURCE_IP_ADDRESS = "umbrella.source.ip_address"
    UMBRELLA_SOURCE_IDENTITY_IDS = "umbrella.source.identity_ids"
    UMBRELLA_DESTINATION_PRIVATE_RESOURCE_TYPES = "umbrella.destination.private_resource_types"

    def visit(
        self,
        umbrella_source_all: typing.Callable[[], T_Result],
        umbrella_source_network_object_ids: typing.Callable[[], T_Result],
        umbrella_source_network_object_group_ids: typing.Callable[[], T_Result],
        umbrella_source_identity_type_ids: typing.Callable[[], T_Result],
        umbrella_source_ip_address: typing.Callable[[], T_Result],
        umbrella_source_identity_ids: typing.Callable[[], T_Result],
        umbrella_destination_private_resource_types: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeNameSource.UMBRELLA_SOURCE_ALL:
            return umbrella_source_all()
        if self is AttributeNameSource.UMBRELLA_SOURCE_NETWORK_OBJECT_IDS:
            return umbrella_source_network_object_ids()
        if self is AttributeNameSource.UMBRELLA_SOURCE_NETWORK_OBJECT_GROUP_IDS:
            return umbrella_source_network_object_group_ids()
        if self is AttributeNameSource.UMBRELLA_SOURCE_IDENTITY_TYPE_IDS:
            return umbrella_source_identity_type_ids()
        if self is AttributeNameSource.UMBRELLA_SOURCE_IP_ADDRESS:
            return umbrella_source_ip_address()
        if self is AttributeNameSource.UMBRELLA_SOURCE_IDENTITY_IDS:
            return umbrella_source_identity_ids()
        if self is AttributeNameSource.UMBRELLA_DESTINATION_PRIVATE_RESOURCE_TYPES:
            return umbrella_destination_private_resource_types()
