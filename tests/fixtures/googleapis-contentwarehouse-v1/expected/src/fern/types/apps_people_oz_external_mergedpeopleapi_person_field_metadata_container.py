

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer(enum.StrEnum):
    """
    DEPRECATED. Use container_type instead. Having the Container be an enum at the PFM message level causes circular dependency when other types try to refer to it. It breaks javascript build targets.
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
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.PROFILE:
            return profile()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.CONTACT:
            return contact()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.CIRCLE:
            return circle()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.PLACE:
            return place()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.ACCOUNT:
            return account()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.EXTERNAL_ACCOUNT:
            return external_account()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.DOMAIN_PROFILE:
            return domain_profile()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.DOMAIN_CONTACT:
            return domain_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.DEVICE_CONTACT:
            return device_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.GOOGLE_GROUP:
            return google_group()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.AFFINITY:
            return affinity()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.RAW_DEVICE_CONTACT:
            return raw_device_contact()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.CONTACT_ANNOTATION:
            return contact_annotation()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer.DELEGATED_CONTACT:
            return delegated_contact()
