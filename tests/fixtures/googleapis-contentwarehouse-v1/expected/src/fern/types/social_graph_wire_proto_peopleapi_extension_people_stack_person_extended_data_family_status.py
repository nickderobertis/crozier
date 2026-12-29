

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataFamilyStatus(enum.StrEnum):
    """
    Whether the person is in the same family as the requesting user. Family here refers to https://families.google.com/families. This information is read from SuperGlue, and can be consumed by clients, e.g. Assistant and Photos. If this field is not set, the person is not in the user's family.
    """

    FAMILY_STATUS_UNSPECIFIED = "FAMILY_STATUS_UNSPECIFIED"
    FAMILY_MEMBER = "FAMILY_MEMBER"

    def visit(
        self, family_status_unspecified: typing.Callable[[], T_Result], family_member: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataFamilyStatus.FAMILY_STATUS_UNSPECIFIED
        ):
            return family_status_unspecified()
        if self is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataFamilyStatus.FAMILY_MEMBER:
            return family_member()
