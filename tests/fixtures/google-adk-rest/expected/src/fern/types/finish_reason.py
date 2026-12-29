

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinishReason(enum.StrEnum):
    """
    Output only. The reason why the model stopped generating tokens.

    If empty, the model has not stopped generating the tokens.
    """

    FINISH_REASON_UNSPECIFIED = "FINISH_REASON_UNSPECIFIED"
    STOP = "STOP"
    MAX_TOKENS = "MAX_TOKENS"
    SAFETY = "SAFETY"
    RECITATION = "RECITATION"
    LANGUAGE = "LANGUAGE"
    OTHER = "OTHER"
    BLOCKLIST = "BLOCKLIST"
    PROHIBITED_CONTENT = "PROHIBITED_CONTENT"
    SPII = "SPII"
    MALFORMED_FUNCTION_CALL = "MALFORMED_FUNCTION_CALL"
    IMAGE_SAFETY = "IMAGE_SAFETY"
    UNEXPECTED_TOOL_CALL = "UNEXPECTED_TOOL_CALL"
    IMAGE_PROHIBITED_CONTENT = "IMAGE_PROHIBITED_CONTENT"
    NO_IMAGE = "NO_IMAGE"
    IMAGE_RECITATION = "IMAGE_RECITATION"
    IMAGE_OTHER = "IMAGE_OTHER"

    def visit(
        self,
        finish_reason_unspecified: typing.Callable[[], T_Result],
        stop: typing.Callable[[], T_Result],
        max_tokens: typing.Callable[[], T_Result],
        safety: typing.Callable[[], T_Result],
        recitation: typing.Callable[[], T_Result],
        language: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        blocklist: typing.Callable[[], T_Result],
        prohibited_content: typing.Callable[[], T_Result],
        spii: typing.Callable[[], T_Result],
        malformed_function_call: typing.Callable[[], T_Result],
        image_safety: typing.Callable[[], T_Result],
        unexpected_tool_call: typing.Callable[[], T_Result],
        image_prohibited_content: typing.Callable[[], T_Result],
        no_image: typing.Callable[[], T_Result],
        image_recitation: typing.Callable[[], T_Result],
        image_other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinishReason.FINISH_REASON_UNSPECIFIED:
            return finish_reason_unspecified()
        if self is FinishReason.STOP:
            return stop()
        if self is FinishReason.MAX_TOKENS:
            return max_tokens()
        if self is FinishReason.SAFETY:
            return safety()
        if self is FinishReason.RECITATION:
            return recitation()
        if self is FinishReason.LANGUAGE:
            return language()
        if self is FinishReason.OTHER:
            return other()
        if self is FinishReason.BLOCKLIST:
            return blocklist()
        if self is FinishReason.PROHIBITED_CONTENT:
            return prohibited_content()
        if self is FinishReason.SPII:
            return spii()
        if self is FinishReason.MALFORMED_FUNCTION_CALL:
            return malformed_function_call()
        if self is FinishReason.IMAGE_SAFETY:
            return image_safety()
        if self is FinishReason.UNEXPECTED_TOOL_CALL:
            return unexpected_tool_call()
        if self is FinishReason.IMAGE_PROHIBITED_CONTENT:
            return image_prohibited_content()
        if self is FinishReason.NO_IMAGE:
            return no_image()
        if self is FinishReason.IMAGE_RECITATION:
            return image_recitation()
        if self is FinishReason.IMAGE_OTHER:
            return image_other()
