

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoPromptPurpose(enum.StrEnum):
    """
    Read-only. This is derived from the containing field value.
    """

    UNKNOWN_PURPOSE = "UNKNOWN_PURPOSE"
    BIRTHDAY = "BIRTHDAY"
    ANNIVERSARY = "ANNIVERSARY"
    SIGNIFICANT_DATE = "SIGNIFICANT_DATE"
    CONNECTION_FREQUENCY = "CONNECTION_FREQUENCY"

    def visit(
        self,
        unknown_purpose: typing.Callable[[], T_Result],
        birthday: typing.Callable[[], T_Result],
        anniversary: typing.Callable[[], T_Result],
        significant_date: typing.Callable[[], T_Result],
        connection_frequency: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoPromptPurpose.UNKNOWN_PURPOSE:
            return unknown_purpose()
        if self is SocialGraphApiProtoPromptPurpose.BIRTHDAY:
            return birthday()
        if self is SocialGraphApiProtoPromptPurpose.ANNIVERSARY:
            return anniversary()
        if self is SocialGraphApiProtoPromptPurpose.SIGNIFICANT_DATE:
            return significant_date()
        if self is SocialGraphApiProtoPromptPurpose.CONNECTION_FREQUENCY:
            return connection_frequency()
