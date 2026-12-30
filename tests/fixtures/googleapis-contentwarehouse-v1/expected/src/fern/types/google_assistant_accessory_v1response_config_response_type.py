

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantAccessoryV1ResponseConfigResponseType(enum.StrEnum):
    """
    Specifies the requested response type.
    """

    RESPONSE_TYPE_UNSPECIFIED = "RESPONSE_TYPE_UNSPECIFIED"
    TEXT = "TEXT"
    TRANSCRIPTION = "TRANSCRIPTION"

    def visit(
        self,
        response_type_unspecified: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        transcription: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantAccessoryV1ResponseConfigResponseType.RESPONSE_TYPE_UNSPECIFIED:
            return response_type_unspecified()
        if self is GoogleAssistantAccessoryV1ResponseConfigResponseType.TEXT:
            return text()
        if self is GoogleAssistantAccessoryV1ResponseConfigResponseType.TRANSCRIPTION:
            return transcription()
