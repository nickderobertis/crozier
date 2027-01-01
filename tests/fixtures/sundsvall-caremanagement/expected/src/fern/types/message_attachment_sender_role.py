

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageAttachmentSenderRole(enum.StrEnum):
    """
    Who sent the file, derived from the message direction: CLIENT (applicant, INBOUND) or CASEWORKER (caseworker, OUTBOUND)
    """

    CLIENT = "CLIENT"
    CASEWORKER = "CASEWORKER"

    def visit(self, client: typing.Callable[[], T_Result], caseworker: typing.Callable[[], T_Result]) -> T_Result:
        if self is MessageAttachmentSenderRole.CLIENT:
            return client()
        if self is MessageAttachmentSenderRole.CASEWORKER:
            return caseworker()
