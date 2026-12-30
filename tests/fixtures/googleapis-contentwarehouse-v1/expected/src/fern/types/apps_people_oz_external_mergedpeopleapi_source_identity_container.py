

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer(enum.StrEnum):
    """
    The type of source. To be deprecated infavor of container_type
    """

    UNKNOWN = "UNKNOWN"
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
    AFFINITY = "AFFINITY"
    RAW_DEVICE_CONTACT = "RAW_DEVICE_CONTACT"
    CONTACT_ANNOTATION = "CONTACT_ANNOTATION"
    DELEGATED_CONTACT = "DELEGATED_CONTACT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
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
        affinity: typing.Callable[[], T_Result],
        raw_device_contact: typing.Callable[[], T_Result],
        contact_annotation: typing.Callable[[], T_Result],
        delegated_contact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.PROFILE:
            return profile()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.CONTACT:
            return contact()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.CIRCLE:
            return circle()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.PLACE:
            return place()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.ACCOUNT:
            return account()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.EXTERNAL_ACCOUNT:
            return external_account()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.DOMAIN_PROFILE:
            return domain_profile()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.DOMAIN_CONTACT:
            return domain_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.DEVICE_CONTACT:
            return device_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.GOOGLE_GROUP:
            return google_group()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.AFFINITY:
            return affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.RAW_DEVICE_CONTACT:
            return raw_device_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.CONTACT_ANNOTATION:
            return contact_annotation()
        if self is AppsPeopleOzExternalMergedpeopleapiSourceIdentityContainer.DELEGATED_CONTACT:
            return delegated_contact()
