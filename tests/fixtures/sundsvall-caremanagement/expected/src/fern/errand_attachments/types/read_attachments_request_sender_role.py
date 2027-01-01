

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ReadAttachmentsRequestSenderRole(enum.StrEnum):
    CLIENT = "CLIENT"
    CASEWORKER = "CASEWORKER"

    def visit(self, client: typing.Callable[[], T_Result], caseworker: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReadAttachmentsRequestSenderRole.CLIENT:
            return client()
        if self is ReadAttachmentsRequestSenderRole.CASEWORKER:
            return caseworker()
