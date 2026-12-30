

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiAffinityContainerType(enum.StrEnum):
    """
    The type of container to which this affinity applies
    """

    UNKNOWN_CONTAINER = "UNKNOWN_CONTAINER"
    PROFILE = "PROFILE"
    CONTACT = "CONTACT"
    CIRCLE = "CIRCLE"
    PLACE = "PLACE"
    ACCOUNT = "ACCOUNT"
    EXTERNAL_ACCOUNT = "EXTERNAL_ACCOUNT"
    DOMAIN_PROFILE = "DOMAIN_PROFILE"
    DOMAIN_CONTACT = "DOMAIN_CONTACT"
    DEVICE_CONTACT = "DEVICE_CONTACT"
    GOOGLE_GROUP = "GOOGLE_GROUP"
    NAMED_CHAT_ROOM = "NAMED_CHAT_ROOM"
    UNNAMED_CHAT_ROOM = "UNNAMED_CHAT_ROOM"
    AFFINITY = "AFFINITY"
    RAW_DEVICE_CONTACT = "RAW_DEVICE_CONTACT"
    CONTACT_ANNOTATION = "CONTACT_ANNOTATION"
    DELEGATED_CONTACT = "DELEGATED_CONTACT"

    def visit(
        self,
        unknown_container: typing.Callable[[], T_Result],
        profile: typing.Callable[[], T_Result],
        contact: typing.Callable[[], T_Result],
        circle: typing.Callable[[], T_Result],
        place: typing.Callable[[], T_Result],
        account: typing.Callable[[], T_Result],
        external_account: typing.Callable[[], T_Result],
        domain_profile: typing.Callable[[], T_Result],
        domain_contact: typing.Callable[[], T_Result],
        device_contact: typing.Callable[[], T_Result],
        google_group: typing.Callable[[], T_Result],
        named_chat_room: typing.Callable[[], T_Result],
        unnamed_chat_room: typing.Callable[[], T_Result],
        affinity: typing.Callable[[], T_Result],
        raw_device_contact: typing.Callable[[], T_Result],
        contact_annotation: typing.Callable[[], T_Result],
        delegated_contact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.UNKNOWN_CONTAINER:
            return unknown_container()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.PROFILE:
            return profile()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.CONTACT:
            return contact()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.CIRCLE:
            return circle()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.PLACE:
            return place()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.ACCOUNT:
            return account()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.EXTERNAL_ACCOUNT:
            return external_account()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.DOMAIN_PROFILE:
            return domain_profile()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.DOMAIN_CONTACT:
            return domain_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.DEVICE_CONTACT:
            return device_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.GOOGLE_GROUP:
            return google_group()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.NAMED_CHAT_ROOM:
            return named_chat_room()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.UNNAMED_CHAT_ROOM:
            return unnamed_chat_room()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.AFFINITY:
            return affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.RAW_DEVICE_CONTACT:
            return raw_device_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.CONTACT_ANNOTATION:
            return contact_annotation()
        if self is AppsPeopleOzExternalMergedpeopleapiAffinityContainerType.DELEGATED_CONTACT:
            return delegated_contact()
