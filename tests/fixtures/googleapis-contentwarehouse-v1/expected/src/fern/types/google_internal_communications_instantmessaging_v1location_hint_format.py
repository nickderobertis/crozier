

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleInternalCommunicationsInstantmessagingV1LocationHintFormat(enum.StrEnum):
    """
    the format of location.
    """

    UNKNOWN = "UNKNOWN"
    E164CALLING = "E164_CALLING"
    ISO31661ALPHA2 = "ISO_3166_1_ALPHA_2"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        e164calling: typing.Callable[[], T_Result],
        iso31661alpha2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleInternalCommunicationsInstantmessagingV1LocationHintFormat.UNKNOWN:
            return unknown()
        if self is GoogleInternalCommunicationsInstantmessagingV1LocationHintFormat.E164CALLING:
            return e164calling()
        if self is GoogleInternalCommunicationsInstantmessagingV1LocationHintFormat.ISO31661ALPHA2:
            return iso31661alpha2()
