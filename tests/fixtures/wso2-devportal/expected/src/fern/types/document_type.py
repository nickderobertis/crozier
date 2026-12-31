

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentType(enum.StrEnum):
    HOWTO = "HOWTO"
    SAMPLES = "SAMPLES"
    PUBLIC_FORUM = "PUBLIC_FORUM"
    SUPPORT_FORUM = "SUPPORT_FORUM"
    API_MESSAGE_FORMAT = "API_MESSAGE_FORMAT"
    SWAGGER_DOC = "SWAGGER_DOC"
    OTHER = "OTHER"

    def visit(
        self,
        howto: typing.Callable[[], T_Result],
        samples: typing.Callable[[], T_Result],
        public_forum: typing.Callable[[], T_Result],
        support_forum: typing.Callable[[], T_Result],
        api_message_format: typing.Callable[[], T_Result],
        swagger_doc: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentType.HOWTO:
            return howto()
        if self is DocumentType.SAMPLES:
            return samples()
        if self is DocumentType.PUBLIC_FORUM:
            return public_forum()
        if self is DocumentType.SUPPORT_FORUM:
            return support_forum()
        if self is DocumentType.API_MESSAGE_FORMAT:
            return api_message_format()
        if self is DocumentType.SWAGGER_DOC:
            return swagger_doc()
        if self is DocumentType.OTHER:
            return other()
