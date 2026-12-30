

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataBirthdayStatus(enum.StrEnum):
    """
    Whether the person has birthday field populated.
    """

    BIRTHDAY_STATUS_UNSPECIFIED = "BIRTHDAY_STATUS_UNSPECIFIED"
    HAS_BIRTHDAY = "HAS_BIRTHDAY"

    def visit(
        self, birthday_status_unspecified: typing.Callable[[], T_Result], has_birthday: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataBirthdayStatus.BIRTHDAY_STATUS_UNSPECIFIED
        ):
            return birthday_status_unspecified()
        if self is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataBirthdayStatus.HAS_BIRTHDAY:
            return has_birthday()
